@echo off
echo ==========================================
echo NovaPay Automated Rollback Script
echo ==========================================

set NAMESPACE=novapay
set DEPLOYMENT=novapay-deployment

echo Checking current rollout status...
kubectl rollout status deployment/%DEPLOYMENT% -n %NAMESPACE%

echo.
echo Starting rollback for %DEPLOYMENT% in namespace %NAMESPACE%...
kubectl rollout undo deployment/%DEPLOYMENT% -n %NAMESPACE%

echo.
echo Verifying rollback status...
kubectl rollout status deployment/%DEPLOYMENT% -n %NAMESPACE%

echo.
echo Current pods after rollback:
kubectl get pods -n %NAMESPACE%

echo.
echo Rollback process completed.
pause