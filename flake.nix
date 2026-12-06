{
  description = "Command-line runner for the popcorn sales allocation notebook";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [
        "aarch64-darwin"
        "aarch64-linux"
        "x86_64-darwin"
        "x86_64-linux"
      ];
      forAllSystems = nixpkgs.lib.genAttrs systems;
      pythonEnv = pkgs: pkgs.python3.withPackages (pythonPackages:
        with pythonPackages; [
          ipykernel
          jupyter
          notebook
          pandas
          papermill
        ]);
    in
    {
      packages = forAllSystems (system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
        in
        {
          default = pkgs.writeShellApplication {
            name = "popcorn-sales-report";
            runtimeInputs = [ pkgs.coreutils (pythonEnv pkgs) ];
            text = ''
              notebook="''${1:-popcorn_sales_allocation.ipynb}"
              output="''${2:-output/popcorn_sales_allocation.ipynb}"
              allocation="''${3:-data-example/sales_allocation.csv}"

              mkdir -p "$(dirname "$output")"

              papermill "$notebook" "$output" \
                -p allocation_file "$allocation"
            '';
          };
        });

      apps = forAllSystems (system: {
        default = {
          type = "app";
          program = "${self.packages.${system}.default}/bin/popcorn-sales-report";
          meta.description = "Execute the popcorn sales allocation notebook";
        };
      });

      devShells = forAllSystems (system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
        in
        {
          default = pkgs.mkShell {
            packages = [ (pythonEnv pkgs) ];
          };
        });
    };
}
