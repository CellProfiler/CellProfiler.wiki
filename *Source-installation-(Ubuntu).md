The following worked for me on Ubuntu 14.10:

First, install most dependencies and get CellProfiler from source:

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
sudo pip install --editable .
```