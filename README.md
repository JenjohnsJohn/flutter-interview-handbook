# flutter-interview-handbook

Flutter interview practice with self-scored scenario cards.

**Developer preview · MIT**

Run `python3 quiz.py` and explain each case before revealing the answer. Count a point only if you can demonstrate the follow-up.

### How do widgets, elements and render objects differ?

Widgets describe configuration. Elements keep identity and connect configurations across frames. Render objects handle layout, painting and hit testing.

**Exercise** — Reorder two editable rows. Explain how a ValueKey based on the record ID changes element reuse.

### Where should a stream subscription live?

Subscribe in initState, replace it in didUpdateWidget when the source changes, and cancel it in dispose.

**Exercise** — Count callbacks after swapping the source twice. The original source must have no remaining listener.

### How do you prevent a stale search result?

Assign a request sequence, ignore stale completions and check mounted before updating UI state. Cancellation alone may race with completion.

**Exercise** — Use two Completers and resolve the newer query first.

### How would you debug scroll jank?

Profile on a physical device, compare UI and raster times, isolate a trace and repeat the same gesture after a single change.

**Exercise** — Compare eager children against a lazy list and report the slow-frame count.

### How does a MethodChannel fail?

A missing handler can throw MissingPluginException. A native error can become PlatformException. Map them to different recovery states.

**Exercise** — Write tests for a missing platform and a permission refusal.

### How do you avoid duplicate offline orders?

Persist an operation ID and payload atomically. The server stores the first result and validates repeated requests against it.

**Exercise** — Simulate a crash after the server commits but before the client acknowledges.

### When should logic leave the UI isolate?

Move measured CPU-heavy work with transferable data to a worker. Awaiting network IO alone does not require another isolate.

**Exercise** — Measure transfer overhead on a small and a large JSON document.

### Which tests belong around a payment screen?

Use unit tests for transitions, widget tests for visible progress, and sandbox integration tests for provider handoff. Assert final server state.

**Exercise** — Interrupt the app during checkout and reopen before the webhook arrives.

## Check locally

```sh
python3 -m unittest
```

See [next steps](ROADMAP.md) and [contribution guidance](CONTRIBUTING.md).
