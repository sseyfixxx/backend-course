set -eu
cd "$(mktemp -d)"
echo '01. Working directory and user'; pwd; whoami
echo '02. Shell variables'; echo "Home: $HOME"; echo "I have \$1 in my pocket"
grade=5; person=Adam; echo "$person is in grade $grade"
mydir=$(pwd); echo "03. Substitution: $mydir"
a=$((5+5)); echo "04. Arithmetic: $a, $((a*2))"
if pwd >/dev/null; then echo '05. Successful command: It works'; fi
if getent passwd "$(whoami)" >/dev/null; then echo '06. Current user exists'; fi
user=anotherUser
if getent passwd "$user" >/dev/null; then echo found; else echo '07. User does not exist'; fi
if getent passwd "$user" >/dev/null; then echo found; elif [ -d /home ]; then echo '08. /home exists'; fi
val=6; if [ "$val" -gt 5 ]; then echo "09. $val > 5"; fi
if [ "$(whoami)" = "$USER" ]; then echo '10. Current user matches USER'; fi
if [[ text > "another text" ]]; then echo '11. text > another text'; fi
export LC_ALL=C
printf 'ali\nAli\n' >myfile
echo '12. Sorted strings:'; sort myfile
if [[ Ali < ali ]]; then echo '13. Ali precedes ali in C locale'; fi
if [ -d "$HOME" ] && [ -f myfile ] && [ -r myfile ] && [ -s myfile ]; then echo '14. Directory and readable nonempty regular file verified'; fi
