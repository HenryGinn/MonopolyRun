import argparse
import subprocess

from monopoly import Monopoly


def main(argv=None):
    args = parse(argv)
    monopoly = Monopoly(args.name)
    monopoly.setup()
    monopoly.load()
    dark = get_dark_mode_string(args.dark_mode)
    figures = get_figures(monopoly)
    output_tex(monopoly, dark, figures)        

def parse(argv):
    parser = argparse.ArgumentParser()
    parse_add_name(parser)
    parse_add_dark_mode(parser)
    args = parser.parse_args(argv)
    return args

def parse_add_name(parser):
    parser.add_argument(
        "name",
        type=str,
        help="Board to be used")

def parse_add_dark_mode(parser):
    parser.add_argument(
        "--dark-mode",
        type=bool,
        default=True,
        help="Whether or not to use dark mode")

def get_dark_mode_string(dark_mode):
    if dark_mode:
        return r"\StyleDark"
    else:
        return r"\StyleNormal"

def get_figures(monopoly):
    figures = [
        line
        for speed in monopoly.solutions["Speed (m/s)"]
        for line in get_figure(monopoly, speed)]
    # The first figure should not be a continued float
    figures = figures[:1] + figures[2:]
    figures = "\n".join(figures)
    return figures

def get_figure(monopoly, speed):
    speed_str = str(speed).replace(".", "_")
    figure = [
        r"\begin{figure}[H]",
        r"\ContinuedFloat",
        r"\centering",
        f"\\RouteFigure{{{speed_str}}}{{{speed}}}{{0.9}}{{{monopoly.name}}}",
        r"\end{figure}",
        r"\vfill",
        ""]
    return figure

def output_tex(monopoly, dark, figures):
    tex = get_tex(monopoly, dark, figures)
    path = monopoly.output_path / "Routes" / "Routes.tex"
    path.parent.mkdir(exist_ok=True)
    with open(path, "w+") as file:
        file.write(tex)
    subprocess.run(
        [
            f"lualatex",
            f"-output-directory={path.parent}",
            f"-jobname={monopoly.name}",
            str(path),
        ],
        cwd=monopoly.base_path / "Essay",
        check=True)

def get_tex(monopoly, dark, figures):
    tex = "\n".join([
        #r"\makeatletter",
        #r"\def\input@path{/home/henry/Documents/Python/RealWorldApplications/MonopolyRun/Essay}",
        #r"\makeatother",
        r"\input{Preamble.tex}",
        dark,
        r"\begin{document}",
        figures,
        r"\end{document}"])
    return tex


if __name__ == "__main__":
    main()
