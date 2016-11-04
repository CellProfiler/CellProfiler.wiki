We recently hired a second software engineer to join the team! Our focus in the near term is on simplifying the code base with an eye towards long-term sustainability and improving CellProfiler's speed. Meanwhile, the [CellProfiler forum](http://forum.cellprofiler.org/) is lively, and the project will soon have 30 contributors, working on 100+ forks. And, CellProfiler will be cited in [4,000](https://scholar.google.com/scholar?q=%22www+cellprofiler+org%22+OR+CellProfiler+OR+%22cellprofiler%22&hl=en&as_sdt=0,22) scientific papers by the end of 2016. 

Here is what we are planning next:

# Features

* process and analyze three-dimensional volumes (Co-funded by the Allen Institute for Cell Science and the NIH)
* [parallel](https://en.wikipedia.org/wiki/Parallel_algorithm) and [out-of-core](https://en.wikipedia.org/wiki/Out-of-core_algorithm) processing and analysis
* Python 3.5 compatibility
* simpler and more stable integration with other open-source bioimaging software projects, like ilastik, ImageJ, and OMERO
* Creating/training deep learning models for biological applications, and making them accessible to biologists.

# Modules

* [Image segmentation](https://en.wikipedia.org/wiki/Image_segmentation)
  * [Active contour model](https://en.wikipedia.org/wiki/Active_contour_model)
  * [Level set method](https://en.wikipedia.org/wiki/Level_set_method)
  * [Graph partition](https://en.wikipedia.org/wiki/Graph_partition)
* [Image stitching](https://en.wikipedia.org/wiki/Image_stitching)
* [Template matching](https://en.wikipedia.org/wiki/Template_matching)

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