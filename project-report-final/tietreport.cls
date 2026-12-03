%% TIET-style final project report class, adapted to the supplied ParkEase reference.
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{tietreport}[2026/12/03 TIET final project report class]
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{report}}
\ProcessOptions\relax
\LoadClass[10pt,oneside,openany]{report}

\RequirePackage[a4paper,left=0.78in,right=0.78in,top=0.68in,bottom=0.68in,headheight=20pt,headsep=11pt]{geometry}
\RequirePackage{graphicx}
\RequirePackage{xcolor}
\RequirePackage{fancyhdr}
\RequirePackage{titlesec}
\RequirePackage{microtype}
\definecolor{tietred}{HTML}{A51E36}
\definecolor{tietgray}{HTML}{6F7378}
\definecolor{reportteal}{HTML}{147D78}

\setlength{\parindent}{1em}
\setlength{\parskip}{0pt}
\linespread{1.02}
\setlength{\emergencystretch}{2em}

%% Running header and centered folio, including chapter-opening pages.
\newcommand{\@tpShortTitle}{Nexora}
\newcommand{\@tpHeaderRight}{UCS503P | TIET}
\newcommand{\ReportShortTitle}[1]{\renewcommand{\@tpShortTitle}{#1}}
\newcommand{\ReportHeaderRight}[1]{\renewcommand{\@tpHeaderRight}{#1}}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\textcolor{reportteal}{\bfseries\@tpShortTitle}\textcolor{tietgray}{\ | Final Project Report}}
\fancyhead[R]{\small\color{tietgray}\@tpHeaderRight}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.45pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{reportteal}\leaders\hrule height \headrulewidth\hfill}}
\renewcommand{\footrulewidth}{0pt}
\fancypagestyle{plain}{%
  \fancyhf{}
  \fancyhead[L]{\small\textcolor{reportteal}{\bfseries\@tpShortTitle}\textcolor{tietgray}{\ | Final Project Report}}
  \fancyhead[R]{\small\color{tietgray}\@tpHeaderRight}
  \fancyfoot[C]{\small\thepage}
  \renewcommand{\headrulewidth}{0.45pt}
  \renewcommand{\headrule}{\hbox to\headwidth{\color{reportteal}\leaders\hrule height \headrulewidth\hfill}}
  \renewcommand{\footrulewidth}{0pt}}

%% Compact, left-aligned chapter hierarchy similar to the reference report.
\titleformat{\chapter}[hang]
  {\normalfont\bfseries\Large}
  {\textcolor{tietred}{\thechapter}}{0.55em}{\color{NexoraNavy}}
\titleformat{name=\chapter,numberless}[hang]
  {\normalfont\bfseries\large}{}{0pt}{}
\titlespacing*{\chapter}{0pt}{0pt}{10pt}
\titleformat{\section}
  {\normalfont\bfseries\normalsize\color{reportteal}}{\thesection}{0.55em}{}
\titlespacing*{\section}{0pt}{8pt}{3pt}
\titleformat{\subsection}
  {\normalfont\bfseries\small}{\thesubsection}{0.55em}{}
\titlespacing*{\subsection}{0pt}{6pt}{2pt}

%% Title-page fields.
\newcommand{\@tpTitle}{Nexora}
\newcommand{\@tpSubtitle}{Campus Opportunity Radar}
\newcommand{\@tpAuthors}{Biswajit Mandal \\ Hardik Satija}
\newcommand{\@tpStudentInfo}{B.E. Third Year, Computer Science and Engineering}
\newcommand{\@tpGroup}{Group: 3C53}
\newcommand{\@tpSubmittedTo}{Course Faculty, UCS503P}
\newcommand{\@tpSubmissionDate}{3 December 2026}
\newcommand{\@tpFooterTitle}{Campus Opportunity Radar and student discovery}
\newcommand{\@tpFooterText}{Profile-based discovery, deterministic recommendations, organizer submission review,\\Gemini-assisted structured extraction and PostgreSQL persistence.}
\newcommand{\ProjectTitle}[1]{\renewcommand{\@tpTitle}{#1}}
\newcommand{\ProjectSubTitle}[1]{\renewcommand{\@tpSubtitle}{#1}}
\renewcommand{\author}[1]{\renewcommand{\@tpAuthors}{#1}}
\newcommand{\TitlePageSubText}[1]{\renewcommand{\@tpStudentInfo}{#1}}
\newcommand{\TitlePageGroup}[1]{\renewcommand{\@tpGroup}{#1}}
\newcommand{\AdvisorName}[1]{\renewcommand{\@tpSubmittedTo}{#1}}
\newcommand{\SubmissionDate}[1]{\renewcommand{\@tpSubmissionDate}{#1}}
\newcommand{\TitlePageFooterTitle}[1]{\renewcommand{\@tpFooterTitle}{#1}}
\newcommand{\TitlePageFooterText}[1]{\renewcommand{\@tpFooterText}{#1}}

\renewcommand{\maketitle}{%
  \begin{titlepage}
    \thispagestyle{empty}
    \centering
    \vspace*{0.18in}
    \includegraphics[width=1.78in]{figures/tiet-logo.png}\par
    \vspace{0.20in}
    {\large\bfseries Thapar Institute of Engineering and Technology\par}
    \vspace{0.08in}
    {\normalsize UCS503P\par}
    \vspace{0.35in}
    {\color{reportteal}\rule{0.80\textwidth}{1.1pt}}\par
    \vspace{0.38in}
    {\fontsize{34}{39}\selectfont\bfseries\color{reportteal} \@tpTitle\par}
    \vspace{0.10in}
    {\Large\bfseries \@tpSubtitle\par}
    \vspace{0.32in}
    {\large\bfseries\color{tietred}FINAL PROJECT REPORT\par}
    \vspace{0.12in}
    {\normalsize Project Report for UCS503P\par}
    \vspace{0.38in}
    {\normalsize\bfseries Submitted to\par}
    \vspace{0.06in}
    {\normalsize \@tpSubmittedTo\par}
    \vspace{0.30in}
    {\normalsize\bfseries Submitted by\par}
    \vspace{0.10in}
    {\normalsize
      \begin{tabular}{@{}l@{\qquad}r@{}}
        \@tpAuthors
      \end{tabular}\par}
    \vspace{0.16in}
    {\small \@tpStudentInfo\par}
    {\small \@tpGroup\par}
    \vspace{0.22in}
    {\normalsize \@tpSubmissionDate\par}
    \vfill
    {\color{tietred}\rule{0.80\textwidth}{0.6pt}}\par
    \vspace{0.12in}
    {\normalsize\bfseries \@tpFooterTitle\par}
    \vspace{0.06in}
    {\normalsize \@tpFooterText\par}
    \vspace{0.25in}
  \end{titlepage}%
}
\endinput
