# Understanding LLM Limitations

A beginner-friendly learning note explaining how Large Language Models
(LLMs) work, the limitations they can have, and how Retrieval-Augmented
Generation (RAG) can help address some of those limitations.

## Overview

Large Language Models generate responses by processing text as tokens
and predicting likely next tokens based on learned patterns and the
context available in an interaction.

Although LLMs are useful, they have limitations. This note introduces
four important ones:

1.  Knowledge cutoff
2.  Context window
3.  Hallucinations
4.  Limited access to private and domain-specific knowledge

It also introduces tokens and explains why they matter when working with
LLMs.

## What You'll Learn

-   How an LLM processes input and generates output
-   What a knowledge cutoff means
-   What a context window is
-   What hallucinations are
-   Why LLMs may not know private or domain-specific information
-   How RAG can help with these limitations
-   What tokens are and how text can be split into tokens

## LLM Limitations and How RAG Helps

  -----------------------------------------------------------------------
  Limitation              Explanation             How RAG Helps
  ----------------------- ----------------------- -----------------------
  Knowledge cutoff        Training knowledge may  Retrieves relevant
                          not include newer       information from
                          information.            external sources that
                                                  can be updated
                                                  independently.

  Context window          A model can process     Retrieves relevant
                          only a limited amount   passages instead of
                          of input and generated  placing an entire
                          text in one             document collection in
                          interaction.            the prompt.

  Hallucinations          A model may generate    Supplies supporting
                          false, fabricated, or   evidence and instructs
                          unsupported             the model to answer
                          information.            using that context.

  Private and             A model does not        Connects the
  domain-specific         automatically have      application to an
  knowledge               access to private files authorized knowledge
                          or internal knowledge   base and retrieves
                          bases.                  relevant information.
  -----------------------------------------------------------------------

**Important:** RAG can help reduce these limitations, but it does not
eliminate hallucinations or remove context-window limits. Retrieved
information must still fit within the model's context window, and access
controls are important when working with private data.

## What Are Tokens?

A token is a unit of text processed by an LLM. It may represent a whole
word, part of a word, punctuation, or another text unit.

The way a sentence is divided into tokens depends on the model's
tokenizer. Therefore, token examples should be treated as illustrative
rather than universal.

## Key Takeaways

-   LLMs generate text by predicting likely next tokens using learned
    patterns and current context.
-   A knowledge cutoff can limit access to newer information.
-   A context window limits how much text a model can handle in one
    interaction.
-   Hallucinations are confident-sounding but false or unsupported
    outputs.
-   LLMs do not automatically have access to private or
    organization-specific information.
-   RAG retrieves relevant external information and provides it to an
    LLM as context.
-   RAG can improve grounding, but it cannot guarantee completely
    correct answers.

## Learning Focus

This note builds foundational understanding of LLM limitations and why
techniques such as Retrieval-Augmented Generation are useful when
building knowledge-based AI applications.

------------------------------------------------------------------------

*Beginner learning notes on Large Language Models and Generative AI.*
