import importlib.util
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

path = Path(__file__).resolve().parents[1] / "integrations/faceless-animation/pixel.py"
spec = importlib.util.spec_from_file_location("pixel", path)
pixel = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pixel)


class PixelTests(unittest.TestCase):
    def test_frames(self):
        first = pixel.frame(0)
        self.assertEqual(len(first), pixel.W * pixel.H * 3)
        self.assertEqual(first, pixel.frame(0))
        self.assertNotEqual(first, pixel.frame(.5))
        self.assertNotEqual(first, pixel.frame(0, "jump", "day"))

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg tools missing")
    def test_render_and_no_overwrite(self):
        encoders = subprocess.check_output(["ffmpeg", "-hide_banner", "-encoders"], text=True)
        if "libx264" not in encoders:
            self.skipTest("libx264 missing")
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "test.mp4"
            pixel.render(target, 1, "walk", "night")
            result = subprocess.check_output([
                "ffprobe", "-v", "error", "-select_streams", "v:0",
                "-show_entries", "stream=width,height,r_frame_rate",
                "-of", "csv=p=0", str(target)], text=True).strip()
            self.assertEqual(result, "1080,1920,30/1")
            subprocess.run(["ffmpeg", "-v", "error", "-i", str(target), "-f", "null", "-"], check=True)
            data = target.read_bytes()
            with self.assertRaises(ValueError):
                pixel.render(target, 1, "walk", "night")
            self.assertEqual(data, target.read_bytes())


if __name__ == "__main__":
    unittest.main()
