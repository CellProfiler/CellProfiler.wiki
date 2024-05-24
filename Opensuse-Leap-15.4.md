```bash
sudo zypper in libmariadb-develmariadb-client gcc-c++ gtk3-devel gtk3 make gcc build-essential
sudo zypper in java-1_8_0-openjdk java-1_8_0-openjdk-devel
sudo zypper in python39 python39-devel

python3.9 -m venv cellprofiler
source cellprofiler/bin/activate
pip install numpy wheel
export JAVA_HOME=/usr/lib64/jvm/java-1.8.0-openjdk/ $ or fail to find jni.h 
pip install cellprofiler
```