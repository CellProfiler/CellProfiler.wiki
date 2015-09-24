The following worked for me on Ubuntu 14.10:

First, install most dependencies and get CellProfiler from source:

```
sudo apt-get install -y git python-h5py python-zmq python-matplotlib cython openjdk-8-jdk python-wxgtk3.0 python-scipy python-mysqldb python-vigra
export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64
export LD_LIBRARY_PATH=/usr/lib/jvm/java-8-openjdk-amd64/jre/lib/amd64/server:/usr/lib/jvm/java-8-openjdk-amd64:/usr/lib/jvm/java-8-openjdk-amd64/include
git clone https://github.com/CellProfiler/CellProfiler.git
cd CellProfiler/
git checkout 2.1.1
```

However, you need to install the `javabridge` and `bioformats` repositories, otherwise you will get the errors below. (For the latter, `bioformats`, the catch is that the `pip` version doesn't work.)

```
Traceback (most recent call last):
  File "CellProfiler.py", line 987, in <module>
    main(sys.argv)
  File "CellProfiler.py", line 199, in main
    from cellprofiler.utilities.cpjvm import cp_start_vm, cp_stop_vm
  File "/home/apurohit/gocode/src/github.com/Cellprofiler/CellProfiler/cellprofiler/utilities/cpjvm.py", line 16, in <module>
    import bioformats
ImportError: No module named bioformats
[.. and ...]
Traceback (most recent call last):
  File "CellProfiler.py", line 987, in <module>
    main(sys.argv)
  File "CellProfiler.py", line 199, in main
    from cellprofiler.utilities.cpjvm import cp_start_vm, cp_stop_vm
  File "/home/apurohit/gocode/src/github.com/Cellprofiler/CellProfiler/cellprofiler/utilities/cpjvm.py", line 15, in <module>
    import javabridge
ImportError: No module named javabridge
```

So, install `javabridge`:

```
sudo pip install javabridge
```

Then manually download the source zip file for `python-bioformats`, and install that:
```
wget https://github.com/CellProfiler/python-bioformats/archive/master.zip
sudo pip install master.zip
```

I am running it on an Ubuntu server and using X-forwarding, so I need to make sure my `$DISPLAY` variable is set:

```
> ssh -X user@server
> echo $DISPLAY
:localhost:12.0
> python Cellprofiler.py 
Success!
```

When creating the batch files running CellProfiler on Linux but controlling it from a Windows through X-tunneling, we got the following error message, which I believe is related to http://trac.wxwidgets.org/ticket/16161:
```
Traceback (most recent call last):
  File "/usr/lib/python2.7/dist-packages/wx-3.0-gtk2/wx/lib/buttons.py", line 369, in OnGainFocus
    self.Update()
  File "/usr/lib/python2.7/dist-packages/wx-3.0-gtk2/wx/_core.py", line 10699, in Update
    return _core_.Window_Update(*args, **kwargs)
PyAssertionError: C++ assertion "Assert failure" failed at ../src/gtk/window.cpp(4052) in GTKSendPaintEvents(): unsupported background style
```
You might fix it by installing the 3.0.2 versions:
http://codelite.org/LiteEditor/WxWidgets30Binaries#toc2
The way we got the error was when clicking the "View output settings" box and then clicking "Analyze Images." the way to fix it is to click the "Images" box at the top (first one in the pipeline), and THEN click "Analyze Images." Voodoo magic, but it solves the problem. The batch file is then saved successfully.

Note that you will still get some _warning_ messages that don't impede the functionality of CellProfiler, namely: the installation of `cellh5` and `ilastik`, both of which you can install on your own. You can decide if you're okay with the warnings:
```
ImportError: No module named ilastik.core.dataMgr
ilastik import: failed to import the ilastik. Please follow the instructions on 
                          "http://www.ilastik.org" to install ilastik
[...]
    import cellh5
ImportError: No module named cellh5
```