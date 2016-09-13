In addition to running CellProfiler’s graphical-or-command-line interface, CellProfiler is usable from any Python environment (e.g. a Python interpreter, Jupyter Notebook, or a Python package). For the moment, the interface described below is private and may be changed in the future. A public (and stable) interface is forthcoming—feedback is encouraged.

```Python
import cellprofiler.pipeline

pipeline = cellprofiler.pipeline.Pipeline()

pipeline.load("example.cppipe")
```