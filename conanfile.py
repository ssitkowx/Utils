from conan             import ConanFile
#from conanPackages     import conanPackages
from conan.tools.cmake import CMake, cmake_layout
from conan.tools.scm   import Git
from conan.tools.cmake import CMakeToolchain, CMakeDeps

class Conan(ConanFile):
    name            = "utils"
    version         = "1.5"
    user            = "ssitkowx"
    channel         = "stable"
    license         = "freeware"
    repoUrl         = "https://github.com/ssitkowx"
    url             = repoUrl + '/' + name + '.git'
    description     = "General class for gpio"
    settings        = "os", "compiler", "build_type", "arch"
    options         = { "shared": [True, False] }
    default_options = { "shared": False         }
    generators      = "CMakeDeps", "CMakeToolchain"
    author          = "sylsit"
    requires        = ["gtest/1.18.0"]
    #downloadPath    = "/home/sylwester/.conan2/download"
    #repoPath        = downloadPath + '/repos'
    #packagePath     = downloadPath + '/packages'
    #packages        = []

    def layout (self):
        cmake_layout (self)
        self.cpp.source.includedirs = ["Project"]

    def source (self):
        git = Git (self)
        git.clone    (url = self.url, target = ".")
        git.checkout (commit = 'tags/' + self.version)

    def build (self):
        if self.settings.os == 'Linux' and self.settings.compiler == 'gcc':
            cmake = CMake (self)
            cmake.configure ()
            cmake.build     (target = "utils")
        else:
            raise Exception ('Unsupported platform or compiler')

    def package (self):
        cmake = CMake(self)
        cmake.install()

    def package_info (self):
        self.cpp_info.libs = ["utils"]
