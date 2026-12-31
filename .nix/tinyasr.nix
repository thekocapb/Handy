# Fetch only the engine and its two helper networks. The speech model
# stays a user download. Hashes correspond to scripts/prepare-tinyasr.py.
{ pkgs }:
let
  revision = "c2e03f26442ab2e4b9e14c3919a85eede2f86d84";
  sources = {
    "Cargo.toml" = "sha256-XauCFGXDxb29vJ7HtnOLdzhQVHcbL3adC5B/7roBNQc=";
    "LICENSE" = "sha256-z8d0m5b2O9McPEK1xHG/dWgUBT6EfBDz6wA0F7xSPTA=";
    "README.md" = "sha256-PyW9OZdkF5j8oJXiqpdiq0rGL2VV4Rw/DGAWgfeUKms=";
    "models/silero_vad.onnx.gz" = "sha256-T0/QlPfQWoUtA3xcGQyR/SwLhwR/T3iNpjrXMi5/vBM=";
    "models/tinypar.tpar.gz" = "sha256-6LNSErQ/1nPef9hs7YE/5EorEmEypSscOU0ifgSRf0w=";
    "src/compat.rs" = "sha256-YUODoM568xyGYyf6ukGNq5kRzTwxJAiK8KDgi2Jfw/A=";
    "src/context.rs" = "sha256-BTI2emZ+cjnRmDaPGWtb4QAQLEg1VEmI8gHeWKiatTE=";
    "src/fbank.rs" = "sha256-iQ1EqblchxNXgEMJlHD265yF8Gv2VimhLqukjmqGsfA=";
    "src/ffi.rs" = "sha256-NTpvprdk84YIGc2XboEWFd84bzKbCHugGXotl1dJEu0=";
    "src/file.rs" = "sha256-XtoLG0BFduCF4sEtgiFPTdC5c3PA8MHWBU73YKHsxK0=";
    "src/kernels.rs" = "sha256-TUfsnS3M1aXRqXqdhvFVYEOSrp8ZuNnaNX+4Tjb24Is=";
    "src/lib.rs" = "sha256-yiqPuIgvGQcfMMw5GEwi4+WUnOPNBKKEFSmmp9+uqwg=";
    "src/lid/ffi.rs" = "sha256-ho779Tb/4r/1BIPrlnGi3AqvNfdimSb30fl6udubiXo=";
    "src/lid/gemm.rs" = "sha256-lsrO0Rv8BgvkYRSxUeoSid0bYIkaSf8XVM/Ln/PYzPo=";
    "src/lid/mod.rs" = "sha256-voqNCM6BfRYX+n0H99EZo+/fg5zYF3hW9Fgml0bQCTQ=";
    "src/model.rs" = "sha256-rZm0f34waAon3/ZKEtNt3dIsAaZfq5eYJoMEYd5brJY=";
    "src/no_std_runtime.rs" = "sha256-MwCSIpOPcXIGP3HDnuaCcRKwj0HKb/xdlGdsenD1l+c=";
    "src/onnx.rs" = "sha256-AxfYKy+BFw8lQVQU7+F9KNNB/+kVD3jWZSVaGgPuAkU=";
    "src/par.rs" = "sha256-NUlVbZeCM4j6MnDMFiBocmWh/X+v5L2LB/+Zog0hwFw=";
    "src/pool.rs" = "sha256-nUUZ1XuNCN/MpvVMBcslwgCtWbPooihzO/+pxOmSbiQ=";
    "src/session.rs" = "sha256-Gl4neL/B9LtVDtVdgpnHWeRfX625Cm7yTFuUDTArMoU=";
    "src/text.rs" = "sha256-LkBCEGBDz4jQNTJCsa5n6kki4cvqTJe0Q86G0IAT89I=";
    "src/tinypar.rs" = "sha256-Ds2+32uQEwssB16j2qQl3swPKofo0PMG54pkTEh+ppQ=";
    "src/vad.rs" = "sha256-7cMo4P60TK3o49Rni9ZmQT55xCcyiBX12CW94YTSqBk=";
    "src/zapformer.rs" = "sha256-RcYKgMvvjgH/Nq3+yj317dnZJMiiQffSzApRolJsqYQ=";

  };
  stage = path: hash:
    let
      file = pkgs.fetchurl {
        url = "https://raw.githubusercontent.com/dkaraush/tinyasr/${revision}/${path}";
        inherit hash;
      };
    in
    "install -Dm444 ${file} $out/${path}";
in
pkgs.runCommand "tinyasr-engine" { nativeBuildInputs = [ pkgs.gzip ]; } ''
  ${pkgs.lib.concatStringsSep "\n" (pkgs.lib.mapAttrsToList stage sources)}
  gzip -dc "$out/models/silero_vad.onnx.gz" > "$out/models/silero_vad.onnx"
  gzip -dc "$out/models/tinypar.tpar.gz" > "$out/models/tinypar.tpar"
''
