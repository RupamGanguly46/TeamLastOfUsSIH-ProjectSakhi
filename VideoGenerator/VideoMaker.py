from moviepy.editor import VideoFileClip, AudioFileClip, concatenate_videoclips

# Input files
video_path = "./VideoGenerator/input_video.mp4"   # your short video
audio_path = "./VideoGenerator/input_audio.mp3"   # your long audio
output_path = "./VideoGenerator/final_output.mp4" # final synced video

# Load video and audio
video_clip = VideoFileClip(video_path)
audio_clip = AudioFileClip(audio_path)

# Get durations
video_duration = video_clip.duration
audio_duration = audio_clip.duration

# Calculate how many full repeats are needed
num_repeats = int(audio_duration // video_duration)

# Calculate remaining time for partial clip
remaining_time = audio_duration % video_duration

# Build final video
clips = [video_clip] * num_repeats
if remaining_time > 0:
    clips.append(video_clip.subclip(0, remaining_time))

final_video = concatenate_videoclips(clips)

# Attach audio and make sure both match perfectly
final_video = final_video.set_audio(audio_clip).set_duration(audio_duration)

# Export final video with audio
final_video.write_videofile(output_path, codec="libx264", audio_codec="aac")
