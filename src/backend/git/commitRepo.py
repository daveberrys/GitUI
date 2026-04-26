import subprocess

def main(repoPath, message, desc):
    try:
        subprocess.run(
            ["git", "add", "."],
            cwd=repoPath, check=True
        )
        subprocess.run(
            ["git", "commit", "-m", message, "-m", desc],
            cwd=repoPath, check=True
        )
        return "Commit successful"
    except Exception as e:
        return f"Error: {str(e)}"