In addition to running CellProfiler’s graphical-or-command-line interface, CellProfiler is usable from any Python environment (e.g. a Python interpreter, Jupyter Notebook, or a Python package).

A public (and stable) interface is forthcoming — [feedback](https://github.com/CellProfiler/CellProfiler/issues) is encouraged.

# Quick start

## CellProfiler pipelines

### Open a pipeline

```Python
import cellprofiler.pipeline

pipeline = cellprofiler.pipeline.Pipeline()

pipeline.load("example.cppipe")
```

### Run a pipeline

```Python
measurements = pipeline.run()
```

### CellProfiler modules

#### Insert a module

```Python
import cellprofiler.modules.smooth

module = cellprofiler.modules.smooth.Smooth()

module.image_name = "example"

module.filtered_image_name = "filtered"
```