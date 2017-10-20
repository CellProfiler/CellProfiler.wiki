We released CellProfiler 3.0! 

It may take us awhile to recover from this pretty substantial overhaul, whose glorious details are described in a [blog post](https://blog.cellprofiler.org/2017/10/16/cellprofiler-3-0-release-faster-better-and-3d/). Meanwhile, CellProfiler is cited in well over [5,000](https://scholar.google.com/scholar?q=%22www+cellprofiler+org%22+OR+CellProfiler+OR+%22cellprofiler%22&hl=en&as_sdt=0,22) scientific papers! 

Here is a sampling of what might be up next:

### Features
* simpler and more stable integration with other open-source bioimaging software projects, like ilastik, ImageJ, and OMERO
* Creating/training deep learning models for biological applications, and creating/improving biologist interfaces to them
* Continuing to add 3D support to various modules

### Paying down technical debt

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