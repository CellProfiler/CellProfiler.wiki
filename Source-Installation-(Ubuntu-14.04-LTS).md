This uses the latest CP version from GIT.

This procedure has been confirmed to work on a clean install of Ubuntu LTS 14.04.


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

You can then run CP, which has been installed in /opt/CellProfiler, as a normal user. The recommended way to do this is:
```
$ cd /opt/CellProfiler
$ python CellProfiler.py
```
