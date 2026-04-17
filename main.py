from moviepy import VideoFileClip

clip = VideoFileClip('C:/Users/Documents/2024-12-10_14-58-36.mp4')
print (clip.fps)
#clip = TextClip("Hello", fontsize=70, stroke_width=5).resize(height=15)
clip.write_gif('myvideo.gif', fps=0.5)


from PIL import Image

def get_gif_duration(file_path):
    with Image.open(file_path) as img:
        duration = 0
        for frame in range(0, img.n_frames):
            img.seek(frame)
            duration += img.info['duration']
        return duration / 1000  # Convert milliseconds to seconds

gif_path = 'myvideo.gif'
duration = get_gif_duration(gif_path)
print(f'The duration of the GIF is {duration} seconds.')
