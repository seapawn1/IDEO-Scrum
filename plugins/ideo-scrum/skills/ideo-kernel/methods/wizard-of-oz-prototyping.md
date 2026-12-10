> Source: Stanford d.school, Design Thinking Bootleg
> License: CC BY-NC-SA 4.0 (c) Hasso Plattner Institute of Design at Stanford University

# Wizard of Oz Prototyping

> Modes: Prototype, Test
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: `Cleaned Transcription` preserves the source wording while removing extraction noise and PDF soft line breaks. `Use Before`, `Use Notes`, and `Do Not Use When` are project-specific notes, not source text.

## Use Before

When you have a clear front-stage interaction concept whose back-end engine, multi-agent orchestration, or data pipeline would be slow or costly to build before validating user value.

## Cleaned Transcription

### Wizard of Oz Prototyping

A wizard of Oz prototype fakes functionality that you want to test with users, saving you the time and money of actually creating it. Wizard of Oz prototypes often refer to prototypes of digital systems, in which the user thinks the response is computer-driven, when in fact it’s human-controlled.

### How to create a Wizard of Oz prototype

Determine what you want to test. Then figure out how to fake that functionality and still give users an authentic experience. You can combine existing tools (tablets, email systems, Powerpoint) with human intervention to create the illusion of functionality. The company Aardvark needed to test user reactions to their online interface for connecting people with questions to qualified people with answers. Instead of coding, they used an instant messaging system and team members behind the scenes to physically route questions and answers to the right people. Wizard of Oz prototypes can be extended beyond the digital realm, to physical prototypes. You could prototype a vending machine without building the mechanics behind it—using a person hidden inside to deliver purchases.

## Use Notes

- Stitch together existing tools, static fixtures, or live human/session intervention behind the curtain so the user experiences authentic responses without knowing the machinery is unbuilt.
- Test whether users actually trust, understand, and act on the output before writing production infrastructure, keeping the simulation strictly out of formal Increments.
- Disclose the simulation appropriately after the learning session and never leave faked plumbing disguised as a shipped Increment.

## Do Not Use When

- Do not fake behavior in ways that breach user trust, privacy, or safety; once front-stage value holds up, validate real technical feasibility explicitly in Sprint `How` / `Increment`.
