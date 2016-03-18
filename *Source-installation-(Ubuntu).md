EDIT: Please give the Ubuntu version this is supposed to work on.

I just confirmed that this does NOT work on a clean install of Ubuntu 14.04 LTS, which only provides older versions of some of the packages and fails later due to an outdated cython version (requires >=0.21, put Ubuntu 14.04 provides 0.20.1post0). So this must be for some newer Ubuntu version. (I think the command given below also lacks libhdf5-dev and python-pip, though the latter is most likely installed on many systems.)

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