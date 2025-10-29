{ pkgs }: {
  deps = [
    pkgs.python311
    pkgs.python311Packages.pip
  ];
  env = {
    PYTHON_LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
      pkgs.libc
    ];
    PYTHONBIN = "${pkgs.python311}/bin/python3.11";
    LANG = "en_US.UTF-8";
    LC_ALL = "en_US.UTF-8";
  };
}
