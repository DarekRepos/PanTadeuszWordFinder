PTWordFinder
============

Count words and phrases in UTF-8 text files from the command line or Python.
PTWordFinder reads the text one line at a time.

How often does the name *Tadeusz* appear in *Pan Tadeusz*?
The answer depends on which forms of the name you count.

.. container:: counts

   **184** occurrences of the substring ``Tadeusz``, including forms such as
   ``Tadeusza`` and ``Tadeuszem``.

   **107** matches for the word ``Tadeusz`` after removing punctuation from
   each token.

Reproduce the counts
--------------------

Use Python 3.10.6 or later. In a virtual environment, get the source and
install the project from the repository root.

.. code-block:: console

   $ git clone https://github.com/DarekRepos/PanTadeuszWordFinder.git
   $ cd PanTadeuszWordFinder
   $ python -m pip install -e .

The repository includes a copy of the poem. In Bash or Zsh, set ``book`` to
its filename and search for the name anywhere in a line.

.. code-block:: console

   $ book=pan-tadeusz-czyli-ostatni-zajazd-na-litwie.txt
   $ python word_counter.py -s "$book" -w Tadeusz
   Found 'Tadeusz' 184 times in 'pan-tadeusz-czyli-ostatni-zajazd-na-litwie.txt'.

Next, create a UTF-8 file called ``names.txt`` containing just the word
``Tadeusz``. Use it as the word list.

.. code-block:: console

   $ python word_counter.py -s "$book" -i names.txt
   Found 107 matching words from 'names.txt' in 'pan-tadeusz-czyli-ostatni-zajazd-na-litwie.txt'.

Each run also prints the elapsed time. To use another text, replace
``"$book"`` with its path. Quote paths that contain spaces.

.. toctree::
   :caption: Guides
   :maxdepth: 2
   :hidden:

   cli
   api

See the :doc:`cli` for examples with punctuation and multiple search terms,
or use the :doc:`api` to work with counts in your own program.
