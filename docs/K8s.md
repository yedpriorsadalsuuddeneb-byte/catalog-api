#catalog-api on GKe autopilot

Rollout Test: request every 0.1s

candidates
1. a
    Policy - Recreate
     19 000
    268 200
2. b
    Policy - Rolling update
      6 000
     81 200
3. c
    Readiness Probe + Graceful time 10s pre-stop + reqeusts 512 MiB
    143 200

    Result: Autopilot default used 2Gi; which was not the requriement for the app. Updated to set resource requestes. Using Rolling update is not enough we need graceful shutdown with a readiness probe 