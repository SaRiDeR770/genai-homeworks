# Checklist: bug report vs autotest log

- [ ] Title describes only what the log shows. No cause, condition or user impact that the log does not state.
- [ ] Environment matches the log.
- [ ] Build or version matches the log exactly.
- [ ] Browser matches the log.
- [ ] Test name matches the log.
- [ ] Every step has the same endpoint, request body and response status as the log.
- [ ] Expected result uses the status from the AssertionError line.
- [ ] Actual result matches the failing step.
- [ ] Retry matches the log: whether the test was retried, and the result.
