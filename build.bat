@echo off
rem Build Orkai C2 Server zip
del orkai_c2_server.zip
zip -r orkai_c2_server.zip src start.sh config
echo Build complete.