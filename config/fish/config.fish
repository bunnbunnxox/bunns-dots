set -g fish_greeting ""

if status is-interactive
    cat ~/.config/theme/sequences-dark.txt 2>/dev/null
    starship init fish | source
    fastfetch
end

starship init fish | source
