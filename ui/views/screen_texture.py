"""Perspective projection of the detector's single planar texture."""
import numpy as np
from PIL import Image
from mpl_toolkits.mplot3d import proj3d
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


class ScreenTexture(Poly3DCollection):
    def __init__(self, x_m, half_width_mm, half_height_mm, rgb):
        y, z = half_width_mm, half_height_mm
        self.corners = np.array([[x_m, -y, z], [x_m, y, z], [x_m, y, -z], [x_m, -y, -z]])
        self.texture = Image.fromarray(rgb).convert("RGBA")
        super().__init__([self.corners], facecolors="none", edgecolors="none")

    def do_3d_projection(self):
        x, y, depth = proj3d.proj_transform(*self.corners.T, self.axes.M)
        self.projected_corners = self.axes.transData.transform(np.column_stack((x, y)))
        return float(np.min(depth))

    def draw(self, renderer):
        corners = self.projected_corners
        bbox = self.axes.bbox
        left = int(max(bbox.xmin, np.floor(corners[:, 0].min())))
        right = int(min(bbox.xmax, np.ceil(corners[:, 0].max())))
        bottom = int(max(bbox.ymin, np.floor(corners[:, 1].min())))
        top = int(min(bbox.ymax, np.ceil(corners[:, 1].max())))
        if right <= left or top <= bottom:
            return
        u, v = corners[:, 0] - left, top - corners[:, 1]
        width, height = self.texture.size
        target_u, target_v = np.array([0, width, width, 0]), np.array([0, 0, height, height])
        matrix = np.zeros((8, 8))
        matrix[0::2, :3] = np.column_stack((u, v, np.ones(4)))
        matrix[1::2, 3:6] = matrix[0::2, :3]
        matrix[0::2, 6:] = -np.column_stack((target_u * u, target_u * v))
        matrix[1::2, 6:] = -np.column_stack((target_v * u, target_v * v))
        try:
            coeffs = np.linalg.solve(matrix, np.column_stack((target_u, target_v)).ravel())
        except np.linalg.LinAlgError:
            return
        tile = self.texture.transform(
            (right - left, top - bottom), Image.Transform.PERSPECTIVE,
            coeffs, resample=Image.Resampling.BILINEAR,
        )
        gc = renderer.new_gc()
        gc.set_clip_rectangle(bbox)
        renderer.draw_image(gc, left, bottom, np.array(tile)[::-1].copy())
        gc.restore()
