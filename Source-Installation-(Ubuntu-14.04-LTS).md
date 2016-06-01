This procedure has been confirmed to work on a clean install of Ubuntu LTS 14.04. You need root (or sudo) access for this to work.

The commands given here use the latest development CP version from GIT. See below if you want another version.

```
$ sudo -i 
# apt-get install cython git openjdk-7-jdk python-h5py python-matplotlib python-mysqldb python-scipy python-vigra python-wxgtk2.8 python-zmq 
# apt-get install libmysqlclient-dev python-pip libhdf5-dev
# pip install --upgrade cython
# pip install dask
# pip install --upgrade six
# git clone https://github.com/CellProfiler/CellProfiler.git /opt/CellProfiler
# cd /opt/CellProfiler/
# python setup.py install
# pip install --editable .
# pip uninstall prokaryote
# pip install prokaryote
# pip install javabridge
# exit
$
```

On Ubuntu Server 14.04 LTS (AWS):
```
sudo apt update
sudo apt upgrade

sudo apt-get install --yes git python-h5py python-matplotlib python-mysqldb python-scipy python-vigra default-jdk libmysqlclient-dev python-pip libhdf5-dev python-zmq python-lxml python-pandas python-scipy python-sklearn python-wxgtk2.8 unzip

sudo apt-get autoremove
sudo -H pip install --upgrade cython
sudo -H pip install --upgrade scikit-image

git clone https://github.com/CellProfiler/CellProfiler.git
cd CellProfiler/
git checkout stable
sudo pip install -e .

```

### Running CP
You can then run CP, which has been installed in /opt/CellProfiler, as a normal user. The recommended way to do this is:
```
$ cd /opt/CellProfiler
$ python CellProfiler.py
```

### Installing a different version
WARNING: Depending on the version, this may need other dependencies, so you may need to do additional steps which are not included in the commands above.

To install the stable version or some specific release of CP instead, first select the one you want from the 'Branch' menu on the CP GitHub page at https://github.com/CellProfiler/CellProfiler. This will give you a URI pointing to the source for that CP version (e.g., https://github.com/CellProfiler/CellProfiler/tree/release_2.1.1 if you want to install CP release_2.1.1). In the git clone command below, replace the default checkout URI (https://github.com/CellProfiler/CellProfiler.git) with that URI. 


### Uninstalling 
Just delete the CP directory, which is at /opt/CellProfiler after following the commands. To uninstall the other packages, see the manual of your Linux distribution.
