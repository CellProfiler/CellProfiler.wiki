In addition to running CellProfiler’s graphical-or-command-line interface, CellProfiler is usable from any Python environment (e.g. a Python interpreter, Jupyter Notebook, or a Python package).

A public (and stable) interface is forthcoming — [feedback](https://github.com/CellProfiler/CellProfiler/issues) is encouraged.

Note that several of the commands below require using code from the [CellProfiler/core](https://github.com/CellProfiler/core) repository
## Quick start

### CellProfiler pipelines

#### Setup environment

```Python
import cellprofiler_core.image
import cellprofiler_core.object
import cellprofiler_core.pipeline
import cellprofiler_core.preferences
import cellprofiler_core.workspace
cellprofiler_core.preferences.set_headless()
```

#### Start the Java VM
```Python
import cellprofiler_core.utilities.java
cellprofiler_core.utilities.java.start_java()
```

#### Open a pipeline
```Python
pipeline = cellprofiler_core.pipeline.Pipeline()

pipeline.load("example.cppipe")
```

#### Create `ImageSetList` and `ImageSet` instances
```Python
image_set_list = cellprofiler_core.image.ImageSetList()

image_set = image_set_list.get_image_set(0)
```

#### Create `Image` instances, name and add them to the `ImageSet` instance
```Python
import skimage.data
x = skimage.data.camera()

image_x = cellprofiler_core.image.Image(x)

image_set.add("x", image_x)

skimage.io.imshow(image_set.get_image("x").pixel_data)
```


#### Create an `ObjectSet` instance, name and add an `Objects` instance
```python
object_set = cellprofiler_core.object.ObjectSet()

objects  = cellprofiler_core.object.Objects()

object_set.add_objects(objects, "example")
```



#### Create a `Measurements` instance
```Python
measurements = cellprofiler_core.measurement.Measurements()
```

#### Create a `Workspace` instance
```Python
workspace = cellprofiler_core.workspace.Workspace(
    pipeline,
    module,
    image_set,
    object_set,
    measurements,
    image_set_list,
)
```

In this case `module` should be a single module object from the pipeline. You can run `pipeline.modules()` to fetch a list of all modules in the current pipeline. For this example workflow you can use `pipeline.modules()[0]` to set the workspace to start from the first module you loaded.


#### Run a pipeline

```Python
output_measurements = pipeline.run(None)
```


***

## Working with single modules

Pipelines can also be generated from scratch.

#### Create a `Module` instance
```python
import cellprofiler.modules.gaussianfilter

module = cellprofiler.modules.gaussianfilter.GaussianFilter()
```

#### Configure a `Module`
```python
module.x_name.value = "x"

module.y_name.value = "y"

module.sigma.value = 4
```

#### Add `Module` to pipeline
```python
pipeline.add_module(module)
```

#### Run a single `Module`
```python
module.run(workspace)

response = image_set.get_image("y")
```