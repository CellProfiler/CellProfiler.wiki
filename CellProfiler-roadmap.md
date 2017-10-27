We released CellProfiler 3.0! 

It may take us awhile to recover from this pretty substantial overhaul, whose glorious details are described in a [blog post](https://blog.cellprofiler.org/2017/10/16/cellprofiler-3-0-release-faster-better-and-3d/). Meanwhile, CellProfiler is cited in well over [5,000](https://scholar.google.com/scholar?q=%22www+cellprofiler+org%22+OR+CellProfiler+OR+%22cellprofiler%22&hl=en&as_sdt=0,22) scientific papers! 

Here is a sampling of what might be up next:

### Features

* Python 3 compatibility
* Continuing to add 3D support to various CellProfiler modules
* dynamically discover and load CellProfiler modules
* multi-platform packages with [Wheel](https://wheel.readthedocs.io/en/latest/)

### Paying down technical debt

* upgrade [wxPython](https://wxpython.org/) to [wxPython-Phoenix](https://wiki.wxpython.org/ProjectPhoenix)
* replace `cellprofiler.analysis` and `cellprofiler.analysis_worker` with [Celery](http://www.celeryproject.org/)
* decouple `cellprofiler.gui` from `cellprofiler`
* replace `centrosome` with `scipy`, `skimage`, and `sklearn`
* replace [Bio-Formats](https://loci.wisc.edu/software/bio-formats) with [imageio](https://imageio.github.io/)
* use [Sphinx](http://www.sphinx-doc.org/en/stable/) for documentation

### Projects distinct from CellProfiler 
We’re also working on new applications and libraries:
* Cytominer, an R package for mining perturbations.
* Keras-ResNet, state-of-the-art convolutional feature extraction.
* Keras-RCNN, state-of-the-art image segmentation and object detection models.
* Skopy, a fast and simple alternative to CellProfiler.