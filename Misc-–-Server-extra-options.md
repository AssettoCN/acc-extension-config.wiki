Update v0.1.69 brings an ability to add extra parameters to servers: a simple INI configuration file hidden in a welcome message. The way it works, message wouldn’t be visible to people with original Assetto Corsa or Assetto Corsa with CSP newer than v0.1.69.

# Available options

### Racing rules

It might be a good idea to set some strict limit for CSP version if you’re using those, to make sure everybody would race in the same conditions.

```ini
[EXTRA_RULES]
ALLOW_WRONG_WAY = 1               ; available since 0.1.69

; There ones are available since 0.1.76:
ENFORCE_BACK_TO_PITS_PENALTY = 1  ; adds penalty during race when using back-to-pits AC command, same 
                                  ; as when using “back to pits” in pause menu
ENFORCE_BACK_TO_PITS_STOP = 1     ; stops back-to-pits AC command from working if car is moving
NO_BACK_TO_PITS = 1               ; disallow back-to-pits AC command and “back to pits” in pause menu
                                  ; (admin would still be able to teleport cars back if needed)

; Change the way pit speed limiter works (available since 0.1.76):
[PITS_SPEED_LIMITER]
DISABLE_FORCED = 1   ; set to 1 to disable forced pits speed limiter; default is 0
KEEP_COLLISIONS = 1  ; set to 1 to activate collisions between cars in pits; default is 0
SPEED_KMH = 80       ; alter pits speed limiter value; default is 80
SPEEDING_PENALTY = DRIVE_THROUGH  ; penalty for violation (for now, either DRIVE_THROUGH 
                                  ; or TELEPORT_TO_PITS with locking controls)
SPEEDING_PENALTY_LAPS = 3
SPEEDING_SUBSEQUENT_PENALTY = TELEPORT_TO_PITS  ; optional, stricter penalty for a second violation 
SPEEDING_SUBSEQUENT_PENALTY_TIME = 30           ; how long controls will be locked, in seconds
```

### Freeroam features

Just some extras for special servers.

```ini
; Allows to change car color in pits with a simple color picker, works with cars 
; with regular skins (available since 0.1.69):
[CUSTOM_COLOR]
ALLOW_IN_PITS = 1
ALLOW_EVERYWHERE = 1  ; choose one or another; 

; Teleports allow to define a bunch of points for cars to jump to quickly, 
; invalidating their lap times. List of possible destinations and a teleport
; button are available in new chat app. For the whole thing to work, choose cars
; that are allowed to teleport in entry list editor in CM (with that CSP 
; button for each entry). Requires a CSP-only server (available since 0.1.69):
[TELEPORT_DESTINATIONS]
POINT_0 = Name          ; destination name
POINT_0_GROUP = Group   ; optional group
POINT_0_POS = X, Y, Z   ; coordinates, can be determined with Objects Inspector
POINT_0_HEADING = 0     ; heading angle in degrees

; Portals for quick jumping from server to server. For now quite limited: both
; servers would need to have the same entry list, with drivers keeping the same
; cars (available since 0.1.76):
[PORTALS]
PORTAL_0 = 192.168.1.30:8081  ; server IP and HTTP port
PORTAL_0_POS = X, Y, Z        ; portal position
PORTAL_0_COLOR = 1, 1, 0, 1   ; optional RGB color and transparency
```

### Chat tweaks

```ini
[CHAT]
SERVER_MESSAGES_ONLY=1  ; stops people from writing messages in chat leaving it 
    ; for admin messages only, available since 0.1.69

; Filters available since available since 0.1.76
MESSAGES_FILTER='…'           ; hide matching messages from other players
COMMANDS_NONADMIN_FILTER='…'  ; hides “you are not an admin” response for commands that match this filter
SERVER_MESSAGES_FILTER='…'    ; hides matching server messages
```

Filters use regular expressions with case-independent partial matching (so to match whole string, use `'^…$'`). Single quote symbols are not required, but it’s better to keep them to make sure symbols like “[” wouldn’t mess up INI parsing.

### Miscellaneous tweaks

```ini
[MUMBLE]
SCALE = 1.0  ; scales world for Mumble voice chat, available since 0.1.75
```

### Replay clips

CSP 0.1.75 adds an ability to quickly save a replay of last N seconds of a race as a separate clip, might be helpful in quickly saving potential conflict situations and resolve them further. All of that works out of the box, but extra server config can define an endpoint for drivers to automatically upload those clips once they’re saved. 

Replays would be zipped and uploaded by sending a POST request with ZIP binary data in body of the request. Also, X-Car-Index header would contain an entry list index of a client.

```ini
; Available since 0.1.75:
[REPLAY_CLIPS]
UPLOAD_URL = 'https://domain.com/endpoint.php?key=X'
DURATION = 30  ; duration in seconds, overriding user choice
```

### Temporary and experimental stuff

All this stuff might get removed in the future and replaced with something better.

```ini
; Activates rain, available since 0.1.69, requires preview builds of CSP since rain
; is still in development. Doesn’t activate rain physics yet.
[RAIN_PREVIEW]
INTENSITY = 0.5
REQUIRED = 1

; Some old experiment in trying to set a new online mode with pursuits. Not sure
; if functional, never really managed to test it properly. Very basic stuff,
; more of a proof-of-concept to see if it would be interesting at all or not.
[PURSUIT_MODE_PREVIEW]
ACTIVE = 1

[EXTRA_DATA]
TYRES_BLOWN_STATE = 0  ; exchanges data on state of blown tyres for particles and
                       ; visually deformed tyre effect, available since 0.1.75
```

# Config encoding

To encode config in welcome message, use following steps:

- Get config bytes (UTF-8 encoding);
- Compress bytes using common zlib algorithm (for C#, SharpCompress can do it);
- Encode result as a base64 string (feel free to trim “=” on the end);
- Append 32 tab symbols and `$CSP0:` in front of resulting string (this way message would be hidden in original AC);
- And then attach it to the welcome message.

Here is an example from Content Manager source code:

```cs
// Actual encoding:
private static readonly string CspConfigSeparator = RepeatString("\t", 32) + "$CSP0:";

private string BuildWelcomeMessage() {
    if (string.IsNullOrWhiteSpace(CspExtraConfig)) return WelcomeMessage;
    return WelcomeMessage + CspConfigSeparator 
        + ToCutBase64(CompressZlib(Encoding.UTF8.GetBytes(CspExtraConfig)));
}

// Helper functions:
public static string RepeatString(string s, int number) {
    var b = new StringBuilder();
    for (var i = 0; i < number; i++) {
        b.Append(s);
    }
    return b.ToString();
}

public static string ToCutBase64(byte[] decoded) {
    return Convert.ToBase64String(decoded).TrimEnd('=');
}

private static byte[] CompressZlib(byte[] data) {
    using (var m = new MemoryStream()) {
        using (var d = new ZlibStream(m, CompressionMode.Compress, CompressionLevel.Level6)) {
            d.WriteBytes(data);
        }
        return m.ToArray();
    }
}
```