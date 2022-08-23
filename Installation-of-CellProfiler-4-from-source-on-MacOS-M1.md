Below are two sets of installation instructions for installation of CellProfiler from source on Macs using the new Apple M1 processor. 

1. [Install homebrew Python](#brew-python-installation)
2. [Install CellProfiler inside a conda environment](#conda-installation)
   - For less conflict problems, it is recommended to follow the conda installation

# Brew Python installation

1. Install brew
    ```
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    ```

2. Update brew
    ```
    brew update
    ```

3. Install python 3.8
    ```
    brew install python@3.8
    echo export PATH="/opt/homebrew/opt/python@3.8/bin:$PATH" >> ~/.zshrc
    ```
    
4. Install Java
    ```
    brew install java
    ```

5. For the system Java wrappers to find this JDK, symlink it with
    ```
    sudo ln -sfn /opt/homebrew/opt/openjdk/libexec/openjdk.jdk /Library/Java/JavaVirtualMachines/openjdk.jdk
    ```

6. Set version in zshrc
    ```
    echo export JAVA_HOME=$(/usr/libexec/java_home -v 1.8) >> ~/.zshrc
    source ~/.zshrc
    ```

7. Brew install the packages requirements
    ```
    brew install freetype mysql
    ```

8. Direct to brew openssl
    ```
    export LDFLAGS="-L$(brew --prefix)/opt/openssl/lib"
    ```

9. Install hdf5
    ```
    brew install hdf5@1.12
    ```

10. Make sure to get the version directory correct for the version installed. Find with `ls /opt/homebrew/Cellar/hdf5/`
    ```
    export HDF5_DIR=/opt/homebrew/Cellar/hdf5/1.12.1_1/
    ```

11. Install wxPython
    ```
    pip3 install wxpython==4.2
    ``` 

12. Install CellProfiler but do not install its dependencies
    1.  We do this so we can use an updated wxPython
    ```
    pip3 install --no-dependencies cellprofiler 
    ```

13. Install CellProfiler dependencies, excluding wxPython
    1. We install CellProfiler dependencies separately like this so we can use an updated wxPython
    2. These are the dependencies found within CellProfiler `setup.py`
    <!-- ">" to get large code output to wrap onto multiple lines on GitHub wiki markdown -->
    >```pip install "boto3>=1.12.28" "cellprofiler-core==4.2.4" "centrosome==1.2.1" "docutils==0.15.2" "h5py~=3.6.0" "imageio>=2.5" "inflect>=2.1" "Jinja2>=2.11.2" "joblib>=0.13" "mahotas>=1.4" "matplotlib==3.1.3" "mysqlclient==1.4.6" "numpy>=1.20.1" "Pillow>=7.1.0" "prokaryote==2.4.4" "python-bioformats==4.0.6" "python-javabridge==4.0.3" "pyzmq~=22.3" "sentry-sdk==0.18.0" "requests>=2.22" "scikit-image>=0.17.2" "scikit-learn>=0.20" "scipy>=1.4.1" "six" "tifffile<2022.4.22"```

14. In the CellProfiler directory, start CellProfiler with: 
    ```
    python3 -m cellprofiler
    ```
    1. If the above does not work, you may have to `pip install pythonw` and then run `pythonw -m cellprofiler`.

# Conda installation

1. Install conda if you don't already have it already. You can install conda through [Anaconda](https://www.anaconda.com/) or minimally with [miniconda](https://docs.conda.io/en/main/miniconda.html)

2. Install java and set up
    ```
    brew install java

   # For the system Java wrappers to find this JDK, symlink it with
    sudo ln -sfn /opt/homebrew/opt/openjdk/libexec/openjdk.jdk /Library/Java/JavaVirtualMachines/openjdk.jdk

   # Set version in zshrc
    echo export JAVA_HOME=$(/usr/libexec/java_home -v 1.8) >> ~/.zshrc
    source ~/.zshrc
    ```

3. Create a Python 3.8 environment with conda
    ```
    conda create --name cellprofiler python=3.8
    ```

4. Activate the conda environment
    ```
    conda activate cellprofiler
    ```

5.  Install dependencies
    1.  python.app is required for pythonw
    ```
    conda install h5py mysqlclient python.app  
    ```

6. Install CellProfiler without dependencies
   ```
    pip install --no-deps cellprofiler
   ```

7. Install CellProfiler dependencies
   1. We install CellProfiler dependencies separately like this so we can use an updated wxPython
   2. These are the dependencies found within CellProfiler `setup.py`
    <!-- ">" to get large code output to wrap onto multiple lines on GitHub wiki markdown -->
    >```pip install "boto3>=1.12.28" "cellprofiler-core==4.2.4" "centrosome==1.2.1" "docutils==0.15.2" "h5py~=3.6.0" "imageio>=2.5" "inflect>=2.1" "Jinja2>=2.11.2" "joblib>=0.13" "mahotas>=1.4" "matplotlib==3.1.3" "mysqlclient==1.4.6" "numpy>=1.20.1" "Pillow>=7.1.0" "prokaryote==2.4.4" "python-bioformats==4.0.6" "python-javabridge==4.0.3" "pyzmq~=22.3" "sentry-sdk==0.18.0" "requests>=2.22" "scikit-image>=0.17.2" "scikit-learn>=0.20" "scipy>=1.4.1" "six" "tifffile<2022.4.22"```

8. Install wxPython 
    ```
    pip install wxpython==4.2
    ```
    1. The following error is expected at this stage and is OK since we've installed our own version of wxPython
    ``` 
    ERROR: pip's dependency resolver does not currently take into account all the packages that are installed. This behaviour is the source of the following dependency conflicts.
    cellprofiler 4.2.4 requires wxPython==4.1.0, which is not installed.
    ```

9.  Open CellProfiler
    - Execute this command from within the cloned CellProfiler repo (get there with `cd CellProfiler`)
    ```
    pythonw -m cellprofiler
    ```