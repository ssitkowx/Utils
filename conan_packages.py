import os, re
from   conan.tools.scm   import Git
from   conan.tools.files import replace_in_file

class ConanPackages:
    def __parse (self, package):
        package_component = (re.split('[/]', package))
        return {'name' : package_component [0], 'version' : package_component [1] }
    
    def __create_repo (self, repo_path):
        print ('Create repository')

        if not os.path.isdir (repo_path):
            os.mkdir (repo_path)
        os.chdir (repo_path)

    def __create_folder_download (self, path : str):
        print ('createFolderDownload')
        if not os.path.isdir (path):
            os.mkdir (path)
        os.chdir (path)

    def __create (self, name, version):
        print ('Create package')
        self.run ('conan create . --name ' + name + ' --version ' + version)

    #def __update_cmakelists (self, project_path, search, replace):
    #    replace_in_file (self, os.path.join (project_path, "CMakeLists.txt"), search, replace, False)
    
    def __clone_repo (self, name, version, repo_path, repo_url):
        print ('Clone repo')

        repoUrl = repo_url + '/' + name + '.git'
        print ('url', repoUrl)

        packagePath = repo_path + '/' + name
        print (packagePath)
        if not os.path.isdir (packagePath):
            git = Git (self)
            git.clone    (url = repoUrl, target = name)
            git.folder = name 
            git.checkout (commit = 'tags/' + version)

        os.chdir (packagePath)

    def install (self, download_path : str, repo_path : str, repo_url : str, packages : list):
        print ('Install')

        #projectPath = os.getcwd ().replace ('/Build/Release','')
        #ConanPackages.__update_cmakelists (self, projectPath, "SET (PackageIncludePath )", "SET (PackageIncludePath " + self.packagePath + ")")
        ConanPackages.__create_folder_download (self, download_path)


        package_names = []
        for package in packages:
            package_component = ConanPackages.__parse (self, package)
            ConanPackages.__create_repo               (self, repo_path)
            ConanPackages.__clone_repo                (self, package_component ['name'], package_component ['version'], repo_path, repo_url)
            ConanPackages.__create                    (self, package_component ['name'], package_component ['version'])

            package_names.append (package_component ['name'])
        print (f"!!!!!!!!!!!!!!!!!!! {package_names}")
        #ConanPackages.__update_cmakelists (self, projectPath, "SET (PackageNames )", "SET (PackageNames " + " ".join (package_names) + ")")
