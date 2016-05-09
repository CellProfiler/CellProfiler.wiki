This uses the latest CP version from GIT.

This procedure has been confirmed to work on a clean install of Ubuntu 15.10. I had to install some additional packages on the clean system though to make it work:

sudo apt-get install libmysqlclient-dev python-pip libhdf5-dev


```
$ sudo apt-get update
$ sudo apt-get install --yes  \
    cython                    \
    git                       \
    openjdk-8-jdk             \
    python-h5py               \
    python-matplotlib         \
    python-mysqldb            \
    python-scipy              \
    python-vigra              \
    python-wxgtk3.0           \
    python-zmq
$ sudo git clone https://github.com/CellProfiler/CellProfiler.git /opt/CellProfiler
$ cd /opt/CellProfiler/
$ sudo python setup.py install
$ sudo pip install --editable .
```

You can then run CP, which has been installed in /opt/CellProfiler, as a normal user. The recommended way to do this is:
```
$ cd /opt/CellProfiler
$ python CellProfiler.py
```
