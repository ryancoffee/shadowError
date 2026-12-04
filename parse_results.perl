#!/usr/bin/perl

use strict;
use warnings;

foreach my $fn (@ARGV) {
    print "parsing $fn\n";
    open(my $fh, '<', $fn) or die "Could not open '$fn': $!";
    my %data;
    while (<$fh>) {
        chomp;
        next if $_ =~ /^\s*$/;
        my @words = split;
        my $type = shift @words;
        print "$type\n";
        my $w = shift @words; 
        my $pcterr = 0;
        my $npixels = 0;
        foreach my $w (@words) {
            if ($w =~ /^\d+\.\d*$/) {
                $pcterr = $w;
                print "pct error = $pcterr\t";
            }
            if ($w =~ /^\d+$/){
                $npixels = $w;
                print "number pixels active = $npixels\n"
            }
        }
        $data{$type}{$npixels} = $pcterr;
    }
    close($fh);

    foreach my $tp (keys %data){
        print "$tp\n";
        my $oname = "$tp\_results.dat";
        print "$oname\n";
        open(OUT, '>', $oname) or die "Could not open '$oname': $!";
        foreach my $np (sort keys %{ $data{$tp} }){
            my $val = $data{$tp}{$np};
            my $s = join("\t",$np,$data{$tp}{$np});
            print OUT "$s\n";
        }
        close(OUT);
    }

}
