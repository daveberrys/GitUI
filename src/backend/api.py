import webview as wv
import sys
import os
from pyder import *

import src.backend.git.diffContent as diffContent
import src.backend.git.diffFiles as diffFiles
import src.backend.git.commitRepo as commitRepo
import src.backend.git.pullRepo as pullRepo
import src.backend.git.pushRepo as pushRepo

class API:
    def __init__(self):
        self.window = wv.active_window()
        self.appID = f"{pyder_domainSystem}.{pyder_projectID}"

    def ping(self):
        return "pong"
    
    def getConfigPath(self):
        if sys.platform == "win32":
            configPath = os.path.join(os.getenv("APPDATA"), self.appID)
        elif sys.platform == "darwin":
            configPath = os.path.join(os.getenv("HOME"), "Library", "Application Support", self.appID)
        elif sys.platform == "linux":
            configPath = os.path.join(os.getenv("HOME"), ".config", self.appID)
        else:
            configPath = os.path.join(os.getenv("HOME"), ".config", self.appID)
        return configPath
    
    def getDiffContent(self, repo, filePath):
        return diffContent.main(repo, filePath)
    def getDiffFiles(self, repo):
        return diffFiles.main(repo)
    def commitRepo(self, repo, message, desc):
        return commitRepo.main(repo, message, desc)
    def pullRepo(self, repo):
        return pullRepo.main(repo)
    def pushRepo(self, repo):
        return pushRepo.main(repo)