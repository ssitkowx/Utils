import os

from conan             import ConanFile
from conan_packages    import ConanPackages
from conan.tools.files import copy, load
from conan.tools.cmake import CMake, cmake_layout

class Conan (ConanFile):
    name            = "utils"
    version         = "1.5"
    license         = "freeware"
    repo_url         = "https://github.com/ssitkowx"
    url             = repo_url + '/' + name + '.git'
    description     = "General class for gpio"
    settings        = "os", "compiler", "build_type", "arch"
    options         = { "shared": [True, False] }
    default_options = { "shared": False         }
    generators      = "CMakeDeps", "CMakeToolchain"
    author          = "sylsit"
    exports         = "conan_packages.py"
    packages        = []
    requires        = ["gtest/cci.20210126"] + packages
    download_path   = "/home/sylwester/.conan2/download"
    repo_path       = download_path + '/repos'

    def layout (self):
        cmake_layout(self)

    def build (self):
        if self.settings.os == 'Linux' and self.settings.compiler == 'gcc':
            cmake = CMake   (self)
            cmake.configure ()
            cmake.build     ()
        else:
            raise Exception ('Unsupported platform or compiler')

    def source (self):
        #load (self, "CMakeLists.txt")
        ConanPackages.install (self, self.download_path,self.repo_path, self.repo_url, self.packages)

    def package (self):
        copy (self, '*.h'  , src = os.path.join (self.source_folder, "Project"), dst = os.path.join (self.package_folder, "include"), keep_path = False)
        copy (self, '*.hpp', src = os.path.join (self.source_folder, "Project"), dst = os.path.join (self.package_folder, "include"), keep_path = False)
        copy (self, '*.hxx', src = os.path.join (self.source_folder, "Project"), dst = os.path.join (self.package_folder, "include"), keep_path = False)
        copy (self, '*.a'  , src = self.build_folder                           , dst = os.path.join (self.package_folder, "lib")    , keep_path = False)

    def package_info (self):
        self.cpp_info.libs = ["utils"]

    def export_sources (self):
        sourcePath = self.recipe_folder

        copy (self, "CMakeLists.txt"   , sourcePath, self.export_sources_folder)
        copy (self, "Tests/*.hpp"      , sourcePath, self.export_sources_folder)
        copy (self, "Tests/*.hxx"      , sourcePath, self.export_sources_folder)
        copy (self, "Tests/*.cxx"      , sourcePath, self.export_sources_folder)
        copy (self, "Project/*.h"      , sourcePath, self.export_sources_folder)
        copy (self, "Project/*.hpp"    , sourcePath, self.export_sources_folder)
        copy (self, "Project/*.cpp"    , sourcePath, self.export_sources_folder)
