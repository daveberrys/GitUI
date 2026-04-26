import subprocess

def main(repoPath, message, desc):
    try:
        subprocess.run(
            ["git", "add", "."],
            cwd=repoPath, check=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        subprocess.run(
            ["git", "commit", "-m", message, "-m", desc],
            cwd=repoPath, check=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        return "Commit successful"
    except Exception as e:
        return f"Error: {str(e)}"