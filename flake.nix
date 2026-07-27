{
  description = "Python 3.12";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-26.05";
    utils.url = "github:numtide/flake-utils";
  };

  outputs = {
    self,
    nixpkgs,
    utils,
  }:
    utils.lib.eachDefaultSystem (system: let
      pkgs = import nixpkgs {inherit system;};
    in {
      devShells.default = pkgs.mkShell {
        buildInputs = with pkgs; [
          python312
        ];

        nativeBuildInputs = with pkgs; [
          pyright
          ruff
        ];

        shellHook = ''
          if [[ ! -d .venv ]]; then
            echo "Creating virtual environment ..."
            python -m venv .venv
          fi

          source .venv/bin/activate
        '';
      };
    });
}
