import subprocess

def main(repoPath):
    try:
        subprocess.run(
            ["git", "pull"],
            cwd=repoPath, capture_output=True, text=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        return "Pull successful"
    except Exception as e:
        return f"Error: {str(e)}"