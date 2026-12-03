while IFS=$'\t' read n u s p; do code=$(curl -s -o /tmp/l.html -w '%{http_code}' -m 20 -L https://$u/login); [ "$code" = 404 ] && code=$(curl -s -o /tmp/l.html -w '%{http_code}' -m 20 -L https://$u/)
h=$(grep -o 'href="[^"]*\.css[^"]*"' /tmp/l.html | grep -v googleapis | head -1 | sed 's/href="//;s/"$//')
if [ -n "$h" ]; then case $h in http*) f=$h;; *) f=https://$u$h;; esac; c=$(curl -s -o /dev/null -w '%{http_code}' -m 20 "$f"); else c=inline; fi
echo "$n page=$code css=$c"; done < urls.tsv
