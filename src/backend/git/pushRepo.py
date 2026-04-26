import subprocess

def main(repoPath):
    try:
        subprocess.run(
            ["git", "push"],
            cwd=repoPath, capture_output=True, text=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        return "Push successful"
    except Exception as e:
        return f"Error: {str(e)}"