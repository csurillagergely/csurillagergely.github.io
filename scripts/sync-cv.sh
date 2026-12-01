#!/bin/sh
set -eu
project=$(cd "$(dirname "$0")/.." && pwd)
source_dir="$project/../CV"
copy_cv() {
    source_file="$source_dir/$1"
    target="$project/docs/assets/$2"
    cmp -s "$source_file" "$target" && return 0
    # LaTeX may still be writing the PDF when the folder changes.
    test "$(head -c 5 "$source_file")" = '%PDF-'
    tail -c 1024 "$source_file" | grep -q '%%EOF'
    temp=$(mktemp "$target.XXXXXX")
    trap 'rm -f "$temp"' EXIT
    cp "$source_file" "$temp"
    chmod 644 "$temp"
    mv "$temp" "$target"
}
copy_cv _LaTeX_CV/cv.pdf Csurilla-CV.pdf
copy_cv _LaTeX_CV_hun/cv_hun.pdf Csurilla-CV-HU.pdf
