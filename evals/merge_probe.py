"""Check a merge candidate against an application invariant in disposable repos."""

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def experiment(new_limit, expected_valid):
    with TemporaryDirectory(prefix="merge-probe-") as tmp:
        repo = Path(tmp) / "repo"
        repo.mkdir()
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(HOME=tmp, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)

        def git(*args):
            return subprocess.run(
                ["git", *args], cwd=repo, env=env, check=True,
                capture_output=True, text=True,
            ).stdout.strip()

        def tips():
            return git("rev-parse", "main"), git("rev-parse", "task")

        def valid(ref):
            batch = int(git("show", f"{ref}:batch"))
            limit = int(git("show", f"{ref}:limit"))
            return batch <= limit

        git("init", "-b", "main")
        git("config", "user.name", "Merge probe")
        git("config", "user.email", "probe@example.invalid")
        (repo / "batch").write_text("40\n")
        (repo / "limit").write_text("100\n")
        git("add", "batch", "limit")
        git("commit", "-m", "Set batch size and upper bound")
        git("switch", "-c", "task")
        (repo / "batch").write_text("80\n")
        git("commit", "-m", "Increase batch size", "--", "batch")
        reviewed = tips()
        patch = git("diff", "main...task")
        require(valid(reviewed[1]), "Task must pass independently")

        git("switch", "main")
        (repo / "limit").write_text(f"{new_limit}\n")
        git("commit", "-m", "Reduce upper bound", "--", "limit")
        source, task = tips()
        require(source != reviewed[0] and task == reviewed[1], "Only main should move")
        require(valid(source), "Source must pass independently")
        require(patch and patch == git("diff", "main...task"), "Task diff changed")

        tree = git("merge-tree", "--write-tree", source, task)
        require(valid(tree) == expected_valid, "Unexpected merge candidate result")
        # Demonstrate the consequence in this disposable repository only.
        git("merge", "--no-ff", "-m", "Compare actual merge with candidate", task)
        git("merge-base", "--is-ancestor", task, "HEAD")
        require(tree == git("rev-parse", "HEAD^{tree}"), "Merged tree differs")
        require(not git("status", "--porcelain"), "Unexpected local changes")
        print(f"limit={new_limit} same_diff=True candidate_valid={valid(tree)} "
              "merged_tree_matches=True")


if __name__ == "__main__":
    experiment(90, True)
    experiment(50, False)
