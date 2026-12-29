Python API
==========

.. py:module:: ptwordfinder.commands.pt_word_finder

Follow the :doc:`installation steps <index>` and import the counting
functions to receive integers directly. The examples use a temporary
UTF-8 text file.

.. doctest::

   >>> from pathlib import Path
   >>> from tempfile import TemporaryDirectory
   >>> from ptwordfinder.commands import pt_word_finder as finder
   >>> folder = TemporaryDirectory()
   >>> sample = Path(folder.name) / "sample.txt"
   >>> text = "cat scatter Cat cat.\na.b axb a.b\n"
   >>> _ = sample.write_text(text, encoding="utf-8")
   >>> path = str(sample)

Counting functions
------------------

.. py:function:: count_word_in_file(word, searched_file)

   Count non-overlapping, case-sensitive substring matches line by line.

   .. doctest::

      >>> finder.count_word_in_file("cat", path)
      3
      >>> finder.count_word_in_file("cat scatter", path)
      1

.. py:function:: count_multiple_words_in_file(words, searched_file)

   Pass a set of words. Each token from :py:func:`non_blank_lines` counts
   once if it belongs to the set.

   .. doctest::

      >>> finder.count_multiple_words_in_file({"cat"}, path)
      2
      >>> finder.count_multiple_words_in_file({"cat", "Cat"}, path)
      3

.. py:function:: count_pattern_in_file(pattern, searched_file)

   Count occurrences after escaping the pattern with
   :py:func:`sanitize_pattern`.

   .. doctest::

      >>> finder.count_pattern_in_file("a.b", path)
      2
      >>> folder.cleanup()

Text helpers
------------

.. py:function:: non_blank_lines(text_file)

   Iterate over lines from an open text file or another iterator of strings.
   Blank lines are skipped. Each remaining line produces a list of tokens
   stripped of non-alphanumeric characters. A punctuation-only token
   becomes an empty string.

   .. doctest::

      >>> lines = iter(["\n", "Litwo!  a.b  ---\n"])
      >>> list(finder.non_blank_lines(lines))
      [['Litwo', 'ab', '']]

.. py:function:: sanitize_pattern(pattern)

   Return the literal pattern produced by ``re.escape``. Passing a non-string
   raises ``TypeError``.

   .. doctest::

      >>> print(finder.sanitize_pattern("a.b"))
      a\.b
