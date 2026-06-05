%{
#include <stdio.h>
%}

DIGIT   [0-9]
LETTER  [a-zA-Z_]
ID      {LETTER}({LETTER}|{DIGIT})*
NUMBER  {DIGIT}+(\.{DIGIT}+)?
STRING  \"([^\\\"]|\\.)*\"

%%

if|else|elif|for|while|def|class|return|import|from|try|except|finally|break|continue|pass|in|is|and|or|not    { printf("KEYWORD : %s\n", yytext); }

{ID}       { printf("IDENTIFIER : %s\n", yytext); }

{NUMBER}   { printf("NUMBER : %s\n", yytext); }

{STRING}   { printf("STRING : %s\n", yytext); }

"=="|"!="|"<="|">="|"**"|"<"|">"|"="|"+"|"-"|"*"|"/"|"%"    { printf("OPERATOR : %s\n", yytext); }

[()\[\]{}:,.]    { printf("DELIMITER : %s\n", yytext); }

"#".*    { printf("COMMENT : %s\n", yytext); }

[ \t\n]+ ;

.    { printf("UNKNOWN : %s\n", yytext); }

%%

int yywrap(void)
{
    return 1;
}

int main(void)
{
    printf("Enter Python code:\n");
    yylex();
    return 0;
}