import subprocess

def main(repoPath, filePath):
    try:
        output = subprocess.run(
            ["git", "diff", filePath],
            cwd=repoPath, capture_output=True, text=True,
        )
        return output.stdout
    except Exception as e:
        return f"Error: {str(e)}"