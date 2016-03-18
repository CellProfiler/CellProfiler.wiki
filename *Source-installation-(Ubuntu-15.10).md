This procedure has been confirmed to work on a clean install of Ubuntu 15.10. I had to install some additional packages on the clean system though to make it work:

sudo apt-get install libmysqlclient-dev python-pip libhdf5-dev

I also confirmed that this does NOT work on a clean install of Ubuntu 14.04 LTS, which only provides older versions of some of the packages and fails during compilation due to an outdated cython version (requires >=0.21, put Ubuntu 14.04 provides 0.20.1post0).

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