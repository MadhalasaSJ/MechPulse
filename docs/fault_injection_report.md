
# Fault Injection and Testing Report

## Project
Edge Gateway Observability and Device Health Dashboard

## 1. Objective

Verify the gateway's ability to handle device disconnections, invalid MQTT messages, incomplete payloads and device recovery.

## 2. Test Results

| Test Case | Expected Result | Observed Result |
|---|---|---|
| Device disconnection | Device becomes stale | Passed |
| Offline detection | Device becomes offline after 60 seconds | Previously observed |
| Malformed JSON | Reject invalid payload | Passed |
| Missing timestamp | Reject incomplete payload | Passed |
| Device recovery | Device returns online | Passed |
| Valid sensor readings | Store readings in SQLite | Passed |

## 3. Invalid Payload Testing

### Test A: Malformed JSON

Input:
{invalid json

Observed:
Payload rejected during JSON decoding.

### Test B: Missing Required Fields

Input:
{
  "device_id": "device_001",
  "temperature": 45
}

Observed:
REJECTED: Missing field: timestamp

## 4. Device Connectivity Testing

The simulator was stopped to simulate a device disconnection.

Observed health transition:
Online -> Stale

After restarting the simulator:
Stale -> Online

The API calculated device health using the last-seen timestamp.

## 5. Database Verification

Observed database records during testing:

| Table | Records |
|---|---:|
| devices | 1 |
| readings | 322 |
| alerts | 50 |
| gateway_events | 6 |

These are recorded test-session counts, not fixed system limits.

## 6. Gateway Event Verification

The gateway_events table recorded:

- MQTT connection events.
- Gateway shutdown event.
- Malformed JSON rejection.
- Missing timestamp rejection.

## 7. Conclusion

The fault-injection tests demonstrated that the edge gateway can validate incoming messages, reject invalid payloads, monitor device connectivity, recover after device reconnection and persist operational events locally.
