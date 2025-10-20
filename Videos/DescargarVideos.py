import yt_dlp

def download_video(link):
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best',
        'outtmlp' : '%(title)s.%(ext)s',
        'merge_output_format':'mp4'

    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
        print("Descarga Completa")



    except Exception as e:
        print(f"Hubo un problema al descargar el video: {e}")

link = str(input("Pega la URL del video a descargar: ")).strip()
download_video(link)

#Main
if(__name__ == '__main__'):
    link = str(input("URL: ")).strip();
    download_video(link);