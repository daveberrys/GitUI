import subprocess

def main(repoPath):
    try:
        output = subprocess.run(
            ["git", "diff", "--name-status"],
            cwd=repoPath, capture_output=True, text=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        return output.stdout
    except Exception as e:
        return f"Error: {str(e)}"