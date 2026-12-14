# Chat app design

The hard requirement is that sender and receiver are connected to different chat servers. The database remembers every message, and Redis pub/sub only carries a message to whoever is online right now.

## Online delivery

When Mia's phone connects to a chat server, that server subscribes to her channel in Redis, named after her user ID. When Ali sends a message, his chat server stores it in the database first, then sends Ali an acknowledgement, then publishes the message to Mia's channel. Redis passes it to the server holding Mia's connection, which pushes it down her WebSocket. The order is store, ack, publish, so nothing is lost if Redis fails.

## Catching up after being offline

Redis pub/sub keeps nothing. A message published while a device is away is gone from Redis, but it is still in the database. When the device reconnects, it sends the ID of the last message it received. The chat server reads every later message of that group from the database and returns them in pages, with a cursor for the next page.

## Reaching a closed app

A phone whose app is closed has no connection to any chat server. The chat server hands a job to the notification service, which looks up the device's push token and calls Apple or Google. They make the phone buzz. When the user opens the app, it catches up from the database.

## Groups

For a group message the chat server reads the members from the link entity and publishes once per member, each to that member's own channel. Groups are capped at 100 members so this fan-out stays cheap.

## Storage and scale

Messages are sharded by group ID, because the main query is the messages of one group after a given ID. Each shard has a leader with one semi-synchronous follower and the rest asynchronous. At 200,000 messages per second and about one petabyte a year, a single leader would not be enough.

## Online status

Each phone sends a heartbeat every 30 seconds, which sets a Redis key with a 90 second time to live. If the heartbeats stop, the key expires and the user is shown as offline.
