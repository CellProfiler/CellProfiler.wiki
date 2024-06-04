Below are two sets of installation instructions for installation of CellProfiler from source on Macs using the Apple M1/M2 processors. 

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
    echo "export JAVA_HOME=\"\$(/usr/libexec/java_home -v 1.8)\"" >> ~/.zshrc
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
    brew install hdf5
    ```

10. Make sure to get the version directory correct for the version installed. Find with `ls $(brew --prefix)/Cellar/hdf5`
    ```
    export HDF5_DIR=/opt/homebrew/Cellar/hdf5/1.14.1/
    ```

11. Install cellprofiler
    ```
    pip3 install "cellprofiler==4.2.6"
    ``` 

12. In the CellProfiler directory, start CellProfiler with: 
    ```
    python3 -m cellprofiler
    ```

# Conda installation

These are instructions to install CellProfiler 4.2.5 and they may need to be modified accordingly to install other versions.

1. Install conda using [Anaconda](https://www.anaconda.com/) or minimally with [miniconda](https://docs.conda.io/en/main/miniconda.html)

2. Create a Python 3.8 environment with conda
    ```
    conda create --name cellprofiler -y python=3.8
    ```

3. Activate the conda environment
    ```
    conda activate cellprofiler
    ```

4. Install java with conda
    ```
    conda install openjdk
    ```

5.  Install dependencies from conda
    1.  python.app is required for pythonw
    ```
    conda install libgfortran h5py mysqlclient python.app 
    ```

6. Install CellProfiler
   ```
    pip install "cellprofiler==4.2.6"
   ```

8.  Run CellProfiler from within its directory
    - Execute this command (note the w after python, this uses the `python.app` package from step 2)
    ```
    pythonw -m cellprofiler
    ```

## Conda installation - debugging mysqlclient issues

`mysql 8.2` has broken some things , so if you have issues installing mysqlclient, the following set of instructions have worked in our hands:

```
# if already had a post-8.2 version of mysql, otherwise, skip this bit
brew uninstall mysql
brew cleanup
rm -rf /opt/homebrew/etc/my.cnf
rm -rf /opt/homebrew/var/mysql
```

then 

```
brew install mysql@8.0
brew services start mysql@8.0
echo 'export PATH="/opt/homebrew/opt/mysql@8.0/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
export LDFLAGS="-L/opt/homebrew/opt/mysql@8.0/lib"    
export CPPFLAGS="-I/opt/homebrew/opt/mysql@8.0/include" 
export PKG_CONFIG_PATH="/opt/homebrew/opt/mysql@8.0/lib/pkgconfig"
conda create --name cellprofiler_426 --force -y python=3.8 python.app scikit-learn==0.24.2 scikit-image==0.18.3 h5py==3.6.0 openjdk
conda activate cellprofiler_426 
pip install mysqlclient==1.4.6
pip install cellprofiler
```