# Features

* [parallel](https://en.wikipedia.org/wiki/Parallel_algorithm) and [out-of-core](https://en.wikipedia.org/wiki/Out-of-core_algorithm) processing and analysis
* process and analyze three-dimensional volumes
* Python 3.5 compatibility

# Modules

* [Image segmentation](https://en.wikipedia.org/wiki/Image_segmentation)
  * [Active contour model](https://en.wikipedia.org/wiki/Active_contour_model)
  * [Level set method](https://en.wikipedia.org/wiki/Level_set_method)
  * [Graph partition](https://en.wikipedia.org/wiki/Graph_partition)
* [Image stitching](https://en.wikipedia.org/wiki/Image_stitching)
* [Template matching](https://en.wikipedia.org/wiki/Template_matching)
* [Video tracking](https://en.wikipedia.org/wiki/Video_tracking)

# Technical debt

* distribute multi-platform packages with [Wheel](https://wheel.readthedocs.io/en/latest/)
* upgrade [wxPython](https://wxpython.org/) to [wxPython-Phoenix](https://wiki.wxpython.org/ProjectPhoenix)
* replace `cellprofiler.analysis` and `cellprofiler.analysis_worker` with [Celery](http://www.celeryproject.org/)
* use [stevedore](http://docs.openstack.org/developer/stevedore/) to dynamically discover and load modules
* decouple `cellprofiler.modules` from `cellprofiler`
* decouple `cellprofiler.gui` from `cellprofiler`
* replace `cellprofiler.image.Image` and `cellprofiler.object.Objects` with NumPy arrays
* replace `centrosome` with `scipy`, `skimage`, and `sklearn`
* replace [Bio-Formats](https://loci.wisc.edu/software/bio-formats) with [imageio](https://imageio.github.io/)
* use [Sphinx](http://www.sphinx-doc.org/en/stable/) for documentation