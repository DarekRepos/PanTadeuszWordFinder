Command-line guide
==================

Run ``python word_counter.py --help`` from the repository root to list the
options. Supply a text file with ``-s`` and choose one search mode.
All three modes are case-sensitive.

For the examples below, save these two lines as ``sample.txt`` in UTF-8.

.. code-block:: text

   cat scatter Cat cat.
   a.b axb a.b

Search for a word or phrase
---------------------------

.. option:: -s PATH, --searched-file PATH

   Path to the text file to search. Required for every mode.

.. option:: -w TEXT, --single-word TEXT

   Count non-overlapping occurrences of the text within each line.
   Enclose a phrase in quotes to keep spaces in the search text.

.. code-block:: console

   $ python word_counter.py -s sample.txt -w cat
   Found 'cat' 3 times in 'sample.txt'.

The lowercase letters ``cat`` occur in ``cat``, ``scatter`` and ``cat.``.
The uppercase ``C`` in ``Cat`` prevents a match.

Count a list of words
---------------------

.. option:: -i FILE, --words-input-file FILE

   Read one search term per line. PTWordFinder trims whitespace and
   deduplicates the list. It prints one combined count across all terms.

Save the following list as ``words.txt``.

.. code-block:: text

   cat
   Cat
   cat

.. code-block:: console

   $ python word_counter.py -s sample.txt -i words.txt
   Found 3 matching words from 'words.txt' in 'sample.txt'.

Here the matches are ``cat``, ``Cat`` and ``cat.``. In the searched file,
the program splits each line at whitespace, removes non-alphanumeric
characters from each token, then compares the entire token with the list.
For example, ``a.b`` becomes ``ab``. Write ``ab`` in the word list to match it.

Match literal punctuation
-------------------------

.. option:: -p TEXT, --pattern TEXT

   Count literal matches on each line. Although the help text mentions
   regular expressions, :py:func:`~ptwordfinder.commands.pt_word_finder.sanitize_pattern`
   escapes metacharacters before matching.

.. code-block:: console

   $ python word_counter.py -s sample.txt -p "a.b"
   Found 2 matches for pattern 'a.b' in 'sample.txt'.

The dot matches an actual period, so ``axb`` is excluded.

Troubleshooting
---------------

* **Missing option** — Check that ``-s`` points to an existing UTF-8 file.
* **Mutually exclusive options** — Use either ``-i`` or ``-w`` in a single
  invocation. Run ``-p`` separately because ``-i`` and ``-w`` take precedence.
* **Unexpected count** — Check capitalization and word boundaries.
  Phrases cannot span lines. For word lists, keep one term per line and
  omit empty lines.
