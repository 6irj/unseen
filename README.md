# Display Capture Policy Manager

> **⚠️ Read before use.** This is a general-purpose privacy tool for your own business or personal screen-sharing and recording sessions. It is provided *as-is*, with no warranty of any kind. **You, the user, are solely responsible for how you use it** — for following your employer's policies, any contracts or agreements you're bound by (NDAs, exam/proctoring terms, platform rules, etc.), and all applicable laws in your jurisdiction. The author(s) of this tool take no responsibility and accept no liability for any use of it, including any unethical, dishonest, or unlawful use by a third party. If you wouldn't be comfortable explaining your use of this tool to the people on the other end of your screen share, don't use it that way.

A Windows desktop tool that lets you control, window by window, what shows up when your screen is **recorded or shared** — while everything stays perfectly normal on your own monitor.

Think of a video call, a screen recording, a livestream, or a remote-support session: you want to share your screen, but not *everything* on it. A password manager, a private chat, a notification, a draft email — none of that is meant for the recording, even though you still need to see and use it yourself. This tool makes specific windows disappear from (or get blacked out in) whatever is capturing your screen, without closing, minimizing, or hiding them from you.

## Who this is for

Anyone who shares or records their screen regularly and wants finer control over what's actually captured than "mute the whole app" or "close everything first":

- People on video calls (Teams, Zoom, Google Meet, Discord, etc.) who keep sensitive windows open during a share
- Streamers and screen-recorders who want to keep notifications, chat apps, or admin tools open but invisible on stream
- Anyone doing a screen-share demo who doesn't want to scramble to close things beforehand
- Remote support / IT sessions where the technician's own tools shouldn't appear to the person being helped (or vice versa)

> It's built for ordinary, legitimate privacy needs at work or at home. Whether a particular use is appropriate in *your* situation — on *your* employer's network, under *your* contracts, during *your* exam or interview, etc. — is your call to make and yours alone.

## What it actually does

It works per-window, not per-app and not by closing anything. You pick one or more open windows from a list, and apply one of these:

- **Ghost** — the window vanishes completely from any capture (screen recording, screen share, screenshot). It's still fully visible and usable on your own screen; it simply isn't there as far as any recording software is concerned.
- **Blackbox** — the window's area shows up as a plain black rectangle in the capture, instead of disappearing outright. Useful when you want viewers to know *something* is there without seeing what it is.
- **Highlight** — the opposite of the other two: the capture shows *only* this one window, and everything else (other apps, the desktop, the taskbar) is hidden. Good for a focused demo of a single app.
- **Full-screen privacy overlay** — a single toggle that blacks out the *entire* screen in the capture, instantly, while your own display keeps working normally. Meant as a panic button: hit it the moment you need to say or show something off the record, then turn it off to resume.

All of this is reversible at any time: a window you've hidden can be restored individually, and there's a single action to undo every active policy at once.

For quick convenience, there's also an optional plaintext local-network chat so you can message other PCs on the same network running the same tool (handy as a lightweight stand-in for "send me a message on Teams" without actually opening Teams) — it is **not encrypted** and is meant for casual, non-sensitive messages only.

Keyboard shortcuts exist for every action above so they can be triggered instantly, without needing to click into the tool first (e.g. while already mid-presentation), and those shortcuts can be customized to whatever keys you prefer.

## How it works, conceptually

Windows itself has a built-in notion of "display affinity" for a window: an application can mark one of its own windows as excluded from screen capture, or as rendering solid black in any capture while remaining visible on the physical monitor. This tool applies that same capability to *other* applications' windows — ones it doesn't own — on your behalf, so you don't need the originating app to support any of this itself. The "capture sees only this window" and "black out everything" behaviors are built from the same primitive, composed to cover the whole screen or everything except one window.

Nothing here touches what's physically drawn on your monitor. A hidden window is still right there, fully interactive, exactly where you left it — it simply isn't present in the separate image that recording or sharing software pulls from Windows.

## Requirements and scope

- **Windows only** (this relies on Windows-specific capture behavior; it has no effect on macOS or Linux).
- Works with any screen-recording or screen-sharing software that uses the normal Windows capture APIs — this covers the overwhelming majority of video-call apps, streaming software, and recording tools.
- It affects what *leaves* your machine through a capture. It is not a content filter, a privacy screen, or a way to prevent someone standing behind you from reading your screen — if someone can see your monitor directly, this tool changes nothing about that.
- It's meant for legitimate privacy during your own voluntary screen sharing — not for defeating monitoring software you don't control, proctoring during an exam, or similar situations where hiding your screen from the other party would be dishonest or against the rules you've agreed to. **Using it that way is a decision made entirely by the person running it, not by this tool or its author.**

## Good to know before using it

- Some windows — typically ones belonging to heavily-protected or system-level processes — can't always be hidden outright. When that happens, the tool falls back to blacking them out instead of leaving them exposed, and will tell you in advance, in the window list, when a window is likely to need that fallback.
- Applying a policy to many windows at once (in particular, "Highlight," which has to deal with every other window on screen) can occasionally take a few seconds per stubborn window rather than being instant — this is a side effect of how thoroughly it tries to hide system-level windows, not a crash.
- The full-screen overlay and the "Highlight" mode are mutually exclusive with each other (turning one on turns the other off), since they both describe "what the capture shows for the whole screen" at once.

## Disclaimer & liability

This tool is offered for lawful, ethical use at a business or personal level — for example, keeping unrelated private windows out of a screen share you've chosen to give. It is **not** designed, intended, or endorsed for use in dishonest, deceptive, or unlawful ways, including but not limited to: evading exam or interview proctoring, misleading an employer, breaching a contract or workplace policy, or hiding activity from monitoring you are legally or contractually required to be subject to.

- The software is provided "as is," without warranty of any kind, express or implied.
- Responsibility for how it is used — and for checking that a given use is allowed under the laws, employment terms, contracts, and platform rules that apply to the person using it — rests entirely with the user.
- The author(s) disclaim all liability for any direct, indirect, incidental, or consequential consequences arising from the use or misuse of this tool, by the person running it or by anyone else.
- If a use of this tool would require deceiving another person or party to get away with it, that use is outside what this tool is meant for, and is undertaken at the user's own risk and on their own responsibility.

## License

Released under the [MIT License](LICENSE) — permissive, and explicit that the software is provided "as is," with no warranty of any kind and no liability accepted by the author(s) for how it's used.
