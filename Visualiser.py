
import matplotlib.pyplot as plt
import numpy as np
import math


def visualise_layouts(layouts, max_layouts=9):

    layouts = layouts[:max_layouts]

    if not layouts:
        print("No layouts to display.")
        return

    count = len(layouts)

    columns = min(3, count)
    rows = math.ceil(count / columns)

    fig, axes = plt.subplots(
        rows, columns,
        figsize=(5 * columns, 5 * rows)
    )

    axes = np.array(axes).reshape(-1)

    for i, layout in enumerate(layouts):

        ax = axes[i]

        pixels = np.array(layout["pixels"])
        ports = layout["ports"]

        grid_size = len(pixels)

        # Display binary image
        ax.imshow(
            pixels,
            cmap="Greys",
            vmin=0,
            vmax=1,
            interpolation="nearest"
        )

        # Mark ports
        for j, (row, col) in enumerate(ports):

            ax.scatter(
                col, row,
                s=120,
                facecolors="none",
                edgecolors="red",
                linewidths=2
            )

            ax.annotate(
                f"P{j+1}",
                (col, row),
                xytext=(5, -12),
                textcoords="offset points",
                color="red",
                fontsize=9
            )

        # Pixel grid
        ax.set_xticks(np.arange(-0.5, grid_size, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, grid_size, 1), minor=True)

        ax.grid(
            which="minor",
            color="gray",
            linewidth=0.4
        )

        ax.tick_params(
            which="minor",
            bottom=False,
            left=False
        )

        ax.set_title(
            f"Layout {layout['layout_id']}"
        )


    # Hide unused subplot axes
    for i in range(count, len(axes)):
        axes[i].set_visible(False)

    plt.tight_layout()
    plt.show()
