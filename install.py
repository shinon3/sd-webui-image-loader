import launch

if not launch.is_installed("psd-tools"):
    launch.run_pip("install psd-tools", "requirements for Image Loader Extension")

