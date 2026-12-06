function webp2jpg
    for img in *webp.
        ffmpeg -hide_banner -loglevel error -i $img (string replace -r '.webp$' '.jpg' $img) && rm $img
    end
end
