cd /tmp/on
for i in $(seq 1 40); do SAMPLES=7 python3 tools/run.py full 1 1663 560 >> render.log 2>&1; n=$(ls frames | wc -l); echo "pass $i frames $n" >> render.log; if [ $n -ge 840 ]; then break; fi; done
echo ALLDONE >> render.log
