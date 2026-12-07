<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

/**
 * district_ids: the other districts a staff member also works in (JSON array of district ids), besides district_id.
 * Empty / NULL: their own district only. Set from the SNOS dashboard ("Barcha tumanlar", several districts per person).
 */
return new class extends Migration
{
    protected $connection = 'bot';

    public function up(): void
    {
        if (! Schema::connection($this->connection)->hasColumn('staff', 'district_ids')) {
            Schema::connection($this->connection)->table('staff', fn (Blueprint $t) => $t->text('district_ids')->nullable());
        }
    }

    public function down(): void
    {
        Schema::connection($this->connection)->table('staff', fn (Blueprint $t) => $t->dropColumn('district_ids'));
    }
};
