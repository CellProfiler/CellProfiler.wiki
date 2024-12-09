The following commands successfully installed Cellprofiler into an up to date Arch Linux system running GNOME in January 2024. This guide assumes you have an AUR helper such as yay installed - if not see https://github.com/Jguer/yay.

At this time, Arch ships with the most recent python version (3.11), however this is not supported yet by Cellprofiler. We need to install an earlier version of Python - 3.8 (tested, working) or 3.9 (not tested but believed to be working).

We also need an up to date java JDK development environment - make sure to install the full JDK, the JRE is not enough as it doesn't contain the javac compiler required to build the python-javabridge cellprofiler dependency.

# Installation
## Cellprofiler

`yay jdk-openjdk`

`yay python38`

`python3.8 -m venv cellprofiler`

`source cellprofiler/bin/activate`

`pip install numpy wheel`

`pip install cellprofiler`

Run the program with:

`cellprofiler`

We can follow this up by installing Cellprofiler Analyst:

## Cellprofiler Analyst

`python3.8 -m venv analyst`

`source analyst/bin/activate`

`pip install wheel pandas seaborn scikit-learn python-javabridge verlib python-bioformats`

`cd analyst`

`git clone https://github.com/CellProfiler/CellProfiler-Analyst.git`

`cd CellProfiler-Analyst`

`pip install .`

And we can run the program with:

`python3.8 CellProfiler-Analyst.py `

# Running the programs

To run both programs in the future, ensure you have activated the relevant virtual environment by going back to your home directory `cd` then running the respective commands, either:

`source cellprofiler/bin/activate` then `cellprofiler` for Cellprofiler, or

`source analyst/bin/activate` then `python3.8 CellProfiler-Analyst.py` for Cellprofiler Analyst.

# Troubleshooting

## During pip install cellprofiler; python-javabridge failed to build; javac not found

Check that you have the jdk-openjdk AUR package installed as that package provides javac. If you have it already, you probably have or had an alternative java environment installed that is conflicting at the system level. Check the environments Arch has access to with 

`archlinux-java status`

Then set the correct default with

`sudo archlinux-java set jdk-openjdk`

You should be able to complete the cellprofiler pip installation now.

## Starting cellprofiler gives ImportError: [some library]: cannot open shared object file: No such file or directory

These errors occur because cellprofiler is expecting a system library that was there when cellprofiler was originally built, but which is no longer available to it (probably because of a system update).

**You'll need to go through the install process again**, so that cellprofiler builds whilst linking to the current system libraries. There may be a way of fixing the issue by diving into the files in the existing python environment, but this way worked for me. 

You will probably want to change the `python3.8 -m venv cellprofiler` command in order to create a different virtual python environment e.g. `python3.8 -m venv cellprof`. This will ensure that your old installation isn't immediately overwritten. Then you can delete the old installation after you have confirmed the new one works and sees all your old projects and files (which should be stored in your home directory). Of course to start the program you will need to be in the new environment rather than the old one (`source cellprof/bin/activate` rather than `source cellprofiler/bin/activate`).