In addition to running CellProfiler’s graphical-or-command-line interface, CellProfiler is usable from any Python environment (e.g. a Python interpreter, Jupyter Notebook, or a Python package).

A public (and stable) interface is forthcoming — [feedback](https://github.com/CellProfiler/CellProfiler/issues) is encouraged.

# Quick start

## CellProfiler pipelines

### Open a pipeline

```Python
import cellprofiler.pipeline
from cellprofiler.utilities.cpjvm import cp_start_vm, cp_stop_vm

cp_start_vm()

pipeline = cellprofiler.pipeline.Pipeline()
pipeline.load("example.cppipe")
measurements = pipeline.run()

cp_stop_vm()
```