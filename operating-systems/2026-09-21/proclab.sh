set -em
cd "$(mktemp -d)"
echo '$ xeyes -center red & jobs'; xeyes -center red & eyes=$!; jobs
echo '$ fg then return after controlled timer'; (sleep 1; kill -TERM "$eyes" 2>/dev/null || true) & fg %1 || true
echo '$ nohup nice -n 5 sleep 20 &'; nohup nice -n 5 sleep 20 >nohup.out 2>&1 & task=$!
sleep .2
echo '$ ps and top for this process'; ps -o pid,comm,ni,stat -p "$task"; top -b -n1 -p "$task" | tail -2
echo '$ renice -n 10 and confirm'; renice -n 10 -p "$task"; ps -o pid,ni -p "$task"
echo '$ kill -s TERM'; kill -s TERM "$task"; wait "$task" || true
echo '$ killall (two private copies of sleep)'; cp /usr/bin/sleep labhw93sleep
./labhw93sleep 30 & one=$!; ./labhw93sleep 30 & two=$!
killall -TERM labhw93sleep; wait "$one" || true; wait "$two" || true
echo '$ at now and verify result'; service atd start >/dev/null 2>&1 || /usr/sbin/atd
echo "date > '$PWD/attestfile'" | at now
for attempt in $(seq 1 70); do [ -s attestfile ] && break; sleep 1; done
cat attestfile
