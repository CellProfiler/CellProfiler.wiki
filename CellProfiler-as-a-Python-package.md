In addition to running CellProfiler’s graphical-or-command-line interface, CellProfiler is usable from any Python environment (e.g. a Python interpreter, Jupyter Notebook, or a Python package).

A public (and stable) interface is forthcoming — [feedback](https://github.com/CellProfiler/CellProfiler/issues) is encouraged.

# Opening a CellProfiler pipeline

```Python
import cellprofiler.pipeline

pipeline = cellprofiler.pipeline.Pipeline()

pipeline.load("example.cppipe")
```

# Running a CellProfiler pipeline

```Python
import cellprofiler.pipeline

pipeline = cellprofiler.pipeline.Pipeline()

pipeline.load("example.cppipe")

measurements = pipeline.run()
```